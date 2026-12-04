/* Stellio 1.3.0 — grille de la bibliothèque PAGINÉE pour les très grosses bibliothèques.
 * Au-delà d'un seuil (30 000 fichiers par défaut ; réglage local : localStorage['stellio-paged-threshold'], 0 = jamais), l'interface ne charge
 * plus toute la liste : elle demande au serveur la première page, puis les suivantes quand on approche du bas de la grille.
 * Le tri (nom, taille, date) et la recherche (nom ou chemin) sont faits par le serveur. Tout ce qui demande la bibliothèque entière
 * (filtres de type, taille, poids, statut, étiquettes, favoris, collections intelligentes, tri par dossier ou étiquette, recherche IA…)
 * déclenche UN chargement complet — le comportement d'avant — puis l'interface fonctionne normalement.
 * Sous le seuil, ce fichier ne change rien. Il partage la portée globale de script.js (allFiles, filteredFiles, currentSort…). */
(function () {
    'use strict';
    const DEFAULT_THRESHOLD = 30000, PAGE = 500, FIRST = 300, REFRESH_MAX = 5000;
    let P = null;                       // null : mode classique
    let extra = [];                     // entrées demandées à la volée (page « déjà imprimé »…), jamais mêlées à allFiles
    // variables de script.js (déclarées avec let : visibles ici par leur nom, mais pas via window)
    const cq = () => (typeof currentSearchQuery !== 'undefined' && currentSearchQuery) || '';
    const csort = () => (typeof currentSort !== 'undefined' && currentSort) || 'name-asc';
    const favOnly = () => typeof showFavoritesOnly !== 'undefined' && !!showFavoritesOnly;
    const tr = (k, fb, p) => { try { const v = I18N.t(k, p); return v && v !== k ? v : fb; } catch (e) { return fb; } };
    const threshold = () => { try { const v = parseInt(localStorage.getItem('stellio-paged-threshold'), 10); if (v >= 0) return v; } catch (e) { /* stockage indisponible */ } return DEFAULT_THRESHOLD; };
    const serverSort = (s) => /^(name|size|date)-(asc|desc)$/.test(s || '') ? s : null;
    const active = () => !!(P && !P.full);
    const toast = (m, t) => { try { showToast(m, t || 'info'); } catch (e) { /* sans incidence */ } };

    function semanticActive() {
        const q = cq().trim();
        return !!(q && typeof lastSemanticResultPaths !== 'undefined' && lastSemanticResultPaths && typeof lastSemanticQuery !== 'undefined' && lastSemanticQuery === q);
    }
    function needsFull() {
        return !!((typeof hasActiveFilters === 'function' && hasActiveFilters()) || favOnly() || !serverSort(csort()) || semanticActive());
    }
    function url(offset, limit, sort, q) {
        return `${API}/api/files?limit=${limit}&offset=${offset}` + (sort ? `&sort=${encodeURIComponent(sort)}` : '') + (q ? `&q=${encodeURIComponent(q)}` : '');
    }
    function afterLoad(res) {
        try {
            window.__bigprintCount = Number(res.headers.get('X-Bigprint-Count') || 0);
            window.StellioSuite?.refreshBigPrintNav?.(window.__bigprintCount);
        } catch (e) { /* menu BigPrint : sans incidence */ }
    }
    function setList(files, d) {
        allFiles = _dedupeFilesByPath(files);
        filteredFiles = [...allFiles];
        P.seen = new Set(allFiles.map(f => f.path));
        P.offset = files.length;
        P.total = d.total;
    }
    function paint() {
        renderFiles();
        updateSidebarCounts(filteredFiles);
        updateFooterCounts();
        setTimeout(() => { try { generateVisibleThumbnails(); } catch (e) { /* sans incidence */ } }, 200);
    }

    // Première page reçue par loadFiles() : on entre en mode paginé si la bibliothèque dépasse le seuil.
    function enter(pd) {
        const thr = threshold();
        if (!thr || !pd || !(pd.total > thr)) return false;
        if (needsFull() || cq().trim()) return false;
        P = { total: pd.total, offset: pd.files.length, sort: serverSort(csort()), q: '', token: 0, loading: false, full: false, fullLoading: false, seen: new Set(pd.files.map(f => f.path)) };
        window.__paged = P;
        console.log(`[Paged] bibliothèque de ${pd.total} fichiers : affichage par pages`);
        return true;
    }

    async function reload(want, limit) {
        if (!P) return;
        const tok = ++P.token;
        P.sort = want.sort; P.q = want.q; P.loading = false;
        try {
            const res = await fetch(url(0, Math.min(REFRESH_MAX, limit || FIRST), want.sort, want.q));
            if (!res.ok || tok !== P.token) return;
            const d = await res.json();
            if (tok !== P.token || !d || !Array.isArray(d.files)) return;
            afterLoad(res);
            setList(d.files, d);
            paint();
        } catch (e) { console.debug('[Paged] rechargement échoué', e); }
    }
    function refresh() { return active() ? reload({ sort: P.sort, q: P.q }, Math.max(FIRST, P.offset)) : Promise.resolve(); }

    async function loadMore() {
        if (!active() || P.loading || P.offset >= P.total) return [];
        P.loading = true;
        const tok = P.token;
        try {
            const res = await fetch(url(P.offset, PAGE, P.sort, P.q));
            if (!res.ok) return [];
            const d = await res.json();
            if (tok !== P.token || !active() || !d || !Array.isArray(d.files)) return [];
            P.total = d.total;
            P.offset = d.files.length ? P.offset + d.files.length : P.total;
            const fresh = d.files.filter(f => !P.seen.has(f.path));
            fresh.forEach(f => P.seen.add(f.path));
            allFiles.push(...fresh);
            filteredFiles.push(...fresh);
            return fresh;
        } catch (e) { return []; } finally { if (P && tok === P.token) P.loading = false; }
    }

    // Appelé par renderChunk() quand toutes les cartes chargées sont dessinées : une sentinelle déclenche la page suivante.
    function armMore(grid, append, isCurrent) {
        const old = document.getElementById('files-page-sentinel');
        if (old) old.remove();
        if (window._filesPageObserver) { window._filesPageObserver.disconnect(); window._filesPageObserver = null; }
        if (!active() || P.offset >= P.total || !grid) return;
        const s = document.createElement('div');
        s.id = 'files-page-sentinel';
        s.className = 'files-more-sentinel';
        s.style.cssText = 'grid-column:1/-1;width:100%;padding:18px;text-align:center;opacity:.7;font-size:13px;';
        s.textContent = `${allFiles.length} / ${P.total}`;
        grid.appendChild(s);
        const more = async () => {
            s.textContent = tr('paged.loading', 'Chargement…');
            const fresh = await loadMore();
            s.remove();
            if (!isCurrent()) return;
            updateFooterCounts();
            if (fresh.length) append(fresh);
            else if (active() && P.offset < P.total) armMore(grid, append, isCurrent);
        };
        if ('IntersectionObserver' in window) {
            window._filesPageObserver = new IntersectionObserver((es) => { if (es.some(e => e.isIntersecting)) { window._filesPageObserver.disconnect(); more(); } }, { rootMargin: '1500px' });
            window._filesPageObserver.observe(s);
        } else { s.style.cursor = 'pointer'; s.onclick = more; }
    }

    // Une fonction a besoin de la bibliothèque entière : un seul chargement complet, puis l'interface redevient classique.
    async function toFull(why) {
        if (!P || P.full || P.fullLoading) return;
        P.fullLoading = true;
        P.token++;
        toast(tr('paged.loading_all', 'Chargement de toute la bibliothèque pour cette fonction…'), 'info');
        try {
            const res = await fetch(`${API}/api/files`);
            if (!res.ok) throw new Error(String(res.status));
            const data = await res.json();
            if (!Array.isArray(data)) throw new Error('format');
            afterLoad(res);
            allFiles = _dedupeFilesByPath(data);
            P.full = true;
            filteredFiles = rebuildFilteredFiles();
            applySorting();
            paint();
            console.log(`[Paged] chargement complet (${why || 'filtre'}) : ${allFiles.length} fichiers`);
        } catch (e) {
            P.fullLoading = false;
            toast(tr('toast.connection_error', 'Erreur de connexion'), 'error');
        }
    }

    // Aligne le serveur sur l'état de l'interface (tri, recherche) ou bascule en chargement complet si besoin.
    function sync() {
        if (!active()) return false;
        if (needsFull()) { toFull('filtre'); return true; }
        const want = { sort: serverSort(csort()), q: cq().trim() };
        if (want.sort !== P.sort || want.q !== P.q) { reload(want); return true; }
        return false;
    }

    // Aides pour les écrans qui lisaient allFiles en entier (tableau de bord, page « déjà imprimé »).
    async function recent() {
        const res = await fetch(url(0, 60, 'date-desc', ''));
        const d = res.ok ? await res.json() : null;
        return d && Array.isArray(d.files) ? d.files : [];
    }
    async function byPaths(paths) {
        const out = [];
        const list = [...new Set((paths || []).filter(Boolean))];
        for (let i = 0; i < list.length; i += 500) {
            const res = await fetch(`${API}/api/files/lookup`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ paths: list.slice(i, i + 500) }) });
            if (res.ok) { const d = await res.json(); if (d && Array.isArray(d.files)) out.push(...d.files); }
        }
        return out;
    }
    async function lookupInto(paths) {
        if (!active()) return;
        const known = new Set(allFiles.map(f => f.path));
        extra = await byPaths((paths || []).filter(p => !known.has(p)));
    }

    let scanTimer = null;
    function noteScan() {
        if (scanTimer || !active()) return;
        scanTimer = setTimeout(() => { scanTimer = null; refresh(); }, 4000);
    }

    function wrap(name, make) {
        const orig = window[name];
        if (typeof orig !== 'function' || orig.__paged) return;
        const w = make(orig);
        w.__paged = true;
        window[name] = w;
    }
    function install() {
        wrap('loadFiles', (o) => function () { return active() ? refresh() : o.apply(this, arguments); });
        wrap('applySorting', (o) => function () { if (active()) { sync(); return; } return o.apply(this, arguments); });
        wrap('renderFiles', (o) => function () { if (active()) sync(); return o.apply(this, arguments); });
        wrap('updateFooterCounts', (o) => function () {
            const r = o.apply(this, arguments);
            if (active()) { const el = document.getElementById('file-count-display'); if (el) el.textContent = _fileCountLabel(P.total); }
            return r;
        });
        wrap('updateSidebarCounts', (o) => function () {
            if (!active()) return o.apply(this, arguments);
            document.querySelectorAll('.filter-tag').forEach(cb => { const sp = cb.closest('.checkbox-label')?.querySelector('.tag-count'); if (sp) sp.textContent = ''; });
        });
        wrap('renderSmartCollections', (o) => function () {
            if (!active()) return o.apply(this, arguments);
            const el = document.getElementById('smart-collections'); if (el) el.innerHTML = '';
        });
        wrap('purgeDeletedFromLibrary', (o) => function (paths) {
            const before = allFiles.length;
            const r = o.apply(this, arguments);
            if (active()) { const n = before - allFiles.length; P.total = Math.max(0, P.total - n); P.offset = Math.max(0, P.offset - n); updateFooterCounts(); }
            return r;
        });
        wrap('runSemanticSearch', (o) => async function () { if (active()) await toFull('recherche IA'); return o.apply(this, arguments); });
        wrap('openAddToProjectModal', (o) => async function () { if (active()) await toFull('projet'); return o.apply(this, arguments); });
    }

    window.StellioPaged = {
        active, enter, armMore, refresh, noteScan, recent, byPaths, lookupInto, toFull, sync,
        extraFiles: () => extra,
        sortQuery: () => { const s = serverSort(csort()); return s ? `&sort=${encodeURIComponent(s)}` : ''; },
        state: () => P,
        threshold
    };
    install();                                              // fonctions déclarées au chargement de script.js
    window.addEventListener('load', install);               // fonctions affectées à window plus tard (idempotent)
})();
