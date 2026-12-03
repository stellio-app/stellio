#!/usr/bin/env python3
"""Stellio — contrôle automatique d'une proposition de plugin (issue « plugin-proposal », 1.2.9). Bibliothèque standard seulement.

  python tools/validate_plugin_proposal.py --body-file issue.md [--title "[Plugin proposal] X"] [--offline] [--json]

Lit le corps d'issue produit par « Proposer un plugin » (Stellio), contrôle les champs, les 4 engagements, puis (sauf --offline)
récupère plugin.json / README / LICENSE sur le dépôt indiqué. Sortie : rapport Markdown (ou JSON) ; code 0 = conforme, 1 = à corriger.
Le corps d'issue est une donnée non fiable : il n'est jamais exécuté ni interprété autrement que par expressions régulières,
et le dépôt n'est contacté qu'à l'adresse https://raw.githubusercontent.com/<auteur>/<dépôt>/HEAD/… (hôte fixe, taille et délai bornés).
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request

ID_RE = re.compile(r'^[a-z0-9][a-z0-9_-]{1,39}$')
REPO_RE = re.compile(r'^https://github\.com/([\w.-]+)/([\w.-]+?)/?$')
PERMS = ('events', 'api:read', 'api:write', 'network', 'ui')
EVENTS = ('print.finished', 'print.failed', 'order.late', 'printer.overload')
SPDX_OK = {'MIT', 'APACHE-2.0', 'BSD-2-CLAUSE', 'BSD-3-CLAUSE', 'ISC', 'MPL-2.0', 'LGPL-3.0', 'GPL-3.0', 'GPL-2.0', 'AGPL-3.0', 'UNLICENSE', 'CC0-1.0'}
COMMITMENTS = ('Public source code', 'Every permission is necessary', 'I am the author', 'Tested in Stellio')
MAX_FETCH = 256 * 1024
MAX_BODY = 20000


def parse_body(body):
    """Extrait les champs « - Clé: valeur » et les cases à cocher. Retourne (champs, engagements cochés, description)."""
    body = (body or '')[:MAX_BODY]
    fields = {}
    for m in re.finditer(r'^- (Name|Id|Repository|Author|License|Tested with Stellio|Permissions|Screenshot): ?(.*)$', body, re.M):
        fields.setdefault(m.group(1), m.group(2).strip())
    if 'Id' in fields:
        fields['Id'] = fields['Id'].strip('`').strip()
    checks = {c: False for c in COMMITMENTS}
    for m in re.finditer(r'^- \[( |x|X)\] (.+)$', body, re.M):
        for c in COMMITMENTS:
            if m.group(2).startswith(c):
                checks[c] = m.group(1).lower() == 'x'
    d = re.search(r'### Description\s*\n(.*?)(?:\n### |\n_Sent from|\Z)', body, re.S)
    return fields, checks, (d.group(1).strip() if d else '')


def check_fields(fields, checks, desc):
    """Contrôles hors-ligne. Retourne la liste des problèmes (chaînes)."""
    errs = []
    for k in ('Name', 'Id', 'Repository', 'Author', 'License', 'Tested with Stellio'):
        if not fields.get(k):
            errs.append(f'Champ obligatoire manquant : {k}.')
    if fields.get('Id') and not ID_RE.match(fields['Id']):
        errs.append('Identifiant invalide : 2 à 40 caractères, minuscules, chiffres, - ou _.')
    if fields.get('Repository') and not REPO_RE.match(fields['Repository']):
        errs.append("L'adresse du dépôt doit être de la forme https://github.com/auteur/depot.")
    if fields.get('Tested with Stellio') and not re.match(r'^\d+\.\d+\.\d+$', fields['Tested with Stellio']):
        errs.append('Version de Stellio testée : attendu « 1.2.9 » (trois nombres).')
    perms = _perms(fields.get('Permissions', ''))
    bad = [p for p in perms if p not in PERMS]
    if bad:
        errs.append('Permission inconnue : ' + ', '.join(bad[:5]) + '.')
    if not 10 <= len(desc) <= 400:
        errs.append('La description doit faire entre 10 et 400 caractères.')
    for c, ok in checks.items():
        if not ok:
            errs.append(f'Engagement non coché : « {c}… ».')
    return errs


def _perms(s):
    return [p.strip() for p in (s or '').split(',') if p.strip() and p.strip() != '-']


def _default_fetch(url):
    if not url.startswith('https://raw.githubusercontent.com/'):
        raise ValueError('hôte refusé')
    req = urllib.request.Request(url, headers={'User-Agent': 'stellio-proposal-check'})
    with urllib.request.urlopen(req, timeout=10) as r:  # noqa: S310 (hôte fixe vérifié ci-dessus)
        return r.read(MAX_FETCH + 1)[:MAX_FETCH]


def check_repo(fields, fetch=_default_fetch):
    """Contrôles sur le dépôt (réseau, ou fonction fetch(url)->bytes|None injectée pour les tests)."""
    errs, warns = [], []
    m = REPO_RE.match(fields.get('Repository', ''))
    if not m:
        return errs, warns
    base = f'https://raw.githubusercontent.com/{m.group(1)}/{m.group(2)}/HEAD/'

    def get(name):
        try:
            return fetch(base + name)
        except (urllib.error.URLError, OSError, ValueError):
            return None
    raw = get('plugin.json')
    if raw is None:
        errs.append('plugin.json introuvable à la racine du dépôt (dépôt privé, vide ou mal orthographié ?).')
        man = None
    else:
        try:
            man = json.loads(raw.decode('utf-8'))
            if not isinstance(man, dict):
                raise ValueError
        except (ValueError, UnicodeDecodeError):
            man = None
            errs.append("plugin.json n'est pas un JSON valide (objet attendu).")
    if man is not None:
        if man.get('id') != fields.get('Id'):
            errs.append(f"L'id de plugin.json ({man.get('id')!r}) diffère de celui de la proposition ({fields.get('Id')!r}).")
        if not re.match(r'^\d+\.\d+\.\d+$', str(man.get('version') or '')):
            errs.append('plugin.json : « version » doit être de la forme 1.0.0.')
        mp = man.get('permissions', [])
        if not isinstance(mp, list) or any(p not in PERMS for p in mp):
            errs.append('plugin.json : « permissions » doit être une liste parmi ' + ', '.join(PERMS) + '.')
        else:
            if set(mp) != set(_perms(fields.get('Permissions', ''))):
                errs.append('Les permissions de la proposition ne correspondent pas à celles de plugin.json.')
            if {'network', 'api:write'} <= set(mp):
                warns.append('Permissions sensibles combinées (network + api:write) : examen manuel renforcé.')
        ev = man.get('events', [])
        if isinstance(ev, list) and any(e not in EVENTS for e in ev):
            errs.append('plugin.json : évènement inconnu dans « events ».')
        lic = str(man.get('license') or '').upper()
        if lic and lic not in SPDX_OK:
            warns.append(f"Licence « {man.get('license')} » hors liste usuelle : vérification manuelle.")
    readme = get('README.md')
    if not readme or len(readme) < 200:
        errs.append('README.md absent ou trop court (200 octets minimum) : il doit expliquer chaque permission.')
    elif man and man.get('permissions'):
        text = readme.decode('utf-8', 'replace')
        miss = [p for p in man['permissions'] if p not in text]
        if miss:
            warns.append('Le README ne mentionne pas : ' + ', '.join(miss) + '.')
    if get('LICENSE') is None and get('LICENSE.md') is None and get('LICENSE.txt') is None:
        errs.append('Fichier LICENSE absent.')
    return errs, warns


def report(errs, warns, fields):
    ok = not errs
    out = ['### ' + ('✅ Proposition conforme' if ok else '❌ Proposition à corriger'), '']
    if fields.get('Id'):
        out.append(f"Plugin : `{fields.get('Id')}` — {fields.get('Repository', '?')}")
        out.append('')
    for e in errs:
        out.append('- ❌ ' + e)
    for w in warns:
        out.append('- ⚠️ ' + w)
    if ok:
        out.append('Contrôles automatiques réussis. Un humain examine encore le code avant l\'ajout au catalogue.')
    else:
        out.append('')
        out.append('Modifiez l\'issue (ou le dépôt) : le contrôle se relance automatiquement.')
    out.append('')
    out.append('_Contrôle automatique : il ne remplace pas la relecture du code._')
    return ok, '\n'.join(out)


def validate(body, offline=False, fetch=_default_fetch):
    fields, checks, desc = parse_body(body)
    errs = check_fields(fields, checks, desc)
    warns = []
    if not errs and not offline:
        e2, w2 = check_repo(fields, fetch)
        errs += e2
        warns += w2
    return report(errs, warns, fields)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--body-file', required=True)
    ap.add_argument('--offline', action='store_true')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args(argv)
    with open(a.body_file, encoding='utf-8', errors='replace') as f:
        body = f.read(MAX_BODY + 1)
    ok, md = validate(body, offline=a.offline)
    print(json.dumps({'ok': ok, 'report': md}, ensure_ascii=False) if a.json else md)
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
