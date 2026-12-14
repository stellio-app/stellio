"""Genere constraints.txt (versions exactes de la fermeture de requirements.txt) depuis l'environnement Python courant.

Usage : python tools/gen_constraints.py          (reecrit constraints.txt ; a lancer dans un venv propre sous Python 3.11)
        python tools/gen_constraints.py --check  (verifie la forme du fichier, sans reseau)
"""
import importlib.metadata as md
import os
import re
import sys

from packaging.requirements import Requirement
from packaging.utils import canonicalize_name

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQ = os.path.join(ROOT, 'requirements.txt')
OUT = os.path.join(ROOT, 'constraints.txt')
HEADER = (
    "# Contraintes de versions exactes de Stellio (fermeture transitive de requirements.txt, resolue sous Python 3.11).\n"
    "# Usage : pip install -r requirements.txt -c constraints.txt\n"
    "# Ne fait qu'EPINGLER ; n'installe rien de plus. Les paquets propres a une plateforme (ex. pyobjc sous macOS) ne sont pas listes.\n"
    "# Regeneration : python tools/gen_constraints.py (venv propre, Python 3.11)  |  Verification : python tools/gen_constraints.py --check\n"
)


def top_level():
    names = []
    for line in open(REQ, encoding='utf-8'):
        line = line.split('#', 1)[0].strip()
        if line:
            names.append(canonicalize_name(Requirement(line).name))
    return names


def closure():
    seen = {}
    stack = top_level()
    while stack:
        name = stack.pop()
        if name in seen:
            continue
        dist = md.distribution(name)
        seen[name] = dist.version
        for raw in dist.requires or []:
            req = Requirement(raw)
            if req.marker is None or req.marker.evaluate({'extra': ''}):
                stack.append(canonicalize_name(req.name))
    return seen


def render(pins):
    return HEADER + ''.join(f'{k}=={v}\n' for k, v in sorted(pins.items()))


def check():
    pins = {}
    for line in open(OUT, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        m = re.fullmatch(r'([A-Za-z0-9_.\-]+)==([A-Za-z0-9_.!+\-]+)', line)
        if not m:
            return [f'ligne invalide : {line}']
        key = canonicalize_name(m.group(1))
        if key in pins:
            return [f'doublon : {key}']
        pins[key] = m.group(2)
    return [f'non epingle : {n}' for n in top_level() if n not in pins]


if __name__ == '__main__':
    if '--check' in sys.argv:
        errs = check()
        print('\n'.join(errs) or 'constraints.txt OK')
        sys.exit(1 if errs else 0)
    open(OUT, 'w', encoding='utf-8', newline='\n').write(render(closure()))
    print('constraints.txt ecrit')
