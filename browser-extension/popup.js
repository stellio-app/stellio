// Envoie l'adresse de l'onglet actif vers la boîte de réception de Stellio (POST /api/v1/imports). Rien n'est téléchargé par l'extension.
const api = typeof browser !== 'undefined' ? browser : chrome;
const $ = (id) => document.getElementById(id);
const say = (t, ok) => { $('msg').textContent = t; $('msg').className = ok ? 'ok' : 'bad'; };
const origin = (u) => { try { const x = new URL(u); return x.protocol + '//' + x.host + '/*'; } catch (e) { return null; } };
let tab = null;
async function loadPreset() {
    try {
        const p = await (await fetch(api.runtime.getURL('preset.json'), {cache: 'no-store'})).json();
        if (p && p.url && p.token) return {url: String(p.url).replace(/\/+$/, ''), token: String(p.token)};
    } catch (e) { /* pas de preset : réglage manuel */ }
    return null;
}
(async () => {
    [tab] = await api.tabs.query({active: true, currentWindow: true});
    $('page').textContent = tab && tab.title ? tab.title : (tab && tab.url) || '';
    let s = await api.storage.local.get(['url', 'token', 'manual']);
    const p = await loadPreset();   // dossier préparé par Stellio : il l'emporte tant que vous n'avez pas enregistré vous-même d'autres réglages
    if (p && (!s.url || !s.token || (!s.manual && (s.url !== p.url || s.token !== p.token)))) { s = {url: p.url, token: p.token, manual: false}; await api.storage.local.set(s); }
    $('url').value = s.url || ''; $('token').value = s.token || '';
    if (!s.url || !s.token) $('cfg').open = true;
})();
$('save').onclick = async () => {
    const url = $('url').value.trim().replace(/\/+$/, ''), o = origin(url);
    if (!o) return say('Adresse invalide', false);
    // on enregistre AVANT de demander l'autorisation : la fenêtre d'autorisation du navigateur ferme ce panneau, et les réglages seraient perdus
    await api.storage.local.set({url, token: $('token').value.trim(), manual: true});
    try { if (!(await api.permissions.contains({origins: [o]}))) { say("Autorisez l'accès à cette adresse dans la fenêtre du navigateur", true); const ok = await api.permissions.request({origins: [o]}); if (!ok) return say("Autorisation refusée pour cette adresse", false); } } catch (e) { /* certains navigateurs l'accordent déjà */ }
    // test de connexion : confirme que l'adresse et le jeton sont bons (et prévient Stellio, qui referme son panneau d'installation)
    try {
        const r = await fetch(url + '/api/v1/me', {headers: {Authorization: 'Bearer ' + $('token').value.trim()}});
        say(r.ok ? 'Enregistré — connecté à Stellio' : (r.status === 401 || r.status === 403 ? 'Enregistré, mais jeton refusé' : 'Enregistré'), r.ok);
    } catch (e) { say('Enregistré, mais Stellio est injoignable', false); }
};
$('send').onclick = async () => {
    let s = await api.storage.local.get(['url', 'token', 'manual']);
    if (!s.url || !s.token) { $('cfg').open = true; return say("Renseignez l'adresse et le jeton", false); }
    if (!tab || !/^https?:/.test(tab.url || '')) return say('Cette page ne peut pas être envoyée', false);
    try {
        const o = origin(s.url);   // autorisation d'accès à l'adresse de Stellio, demandée au clic (geste utilisateur requis)
        try { if (o && !(await api.permissions.contains({origins: [o]})) && !(await api.permissions.request({origins: [o]}))) return say("Autorisation refusée pour cette adresse", false); } catch (e) { /* certains navigateurs l'accordent déjà */ }
        const post = (tok) => fetch(s.url + '/api/v1/imports', {method: 'POST', headers: {'Content-Type': 'application/json', Authorization: 'Bearer ' + tok}, body: JSON.stringify({url: tab.url, title: tab.title || ''})});
        let r = await post(s.token);
        if (r.status === 401 || r.status === 403) {   // jeton remplacé depuis (bouton « Installer » recliqué dans Stellio) : on relit le dossier de l'extension et on réessaie une fois
            const p = await loadPreset();
            if (p && p.url === s.url && p.token !== s.token) { s = {...s, token: p.token, manual: false}; await api.storage.local.set({token: p.token, manual: false}); $('token').value = p.token; r = await post(p.token); }
        }
        const j = await r.json().catch(() => ({}));
        if (r.status === 201) say("Envoyé : ouvrez « Télécharger » dans Stellio", true);
        else if (r.ok) say('Déjà dans la boîte de réception', true);
        else say(r.status === 401 || r.status === 403 ? 'Jeton refusé (droit « écriture » requis)' : (j.error || 'Erreur ' + r.status), false);
    } catch (e) { say('Stellio injoignable (' + s.url + ') — vérifiez l\'adresse dans Réglages', false); }
};
