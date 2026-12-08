// Vérifie relay/worker.js quand les pièces jointes sont rangées dans une release GitHub (sans R2), avec un faux GitHub. Aucun accès réseau.
import assert from 'node:assert/strict';
import worker from '../relay/worker.js';

const png = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 13, 1, 2, 3, 4]);
const webm = new Uint8Array([0x1a, 0x45, 0xdf, 0xa3, 0, 0, 0, 0, 0, 0, 0, 0, 1, 2]);
const env = { GITHUB_TOKEN: 't', HMAC_SECRET: 's', GITHUB_REPO: 'o/r' };
const req = (path, o = {}) => new Request('https://relay.test' + path, o);
const up = (bytes, name) => req('/media', { method: 'POST', body: bytes, headers: { 'content-length': String(bytes.length), 'X-Media-Name': encodeURIComponent(name) } });

// faux GitHub
const gh = { releases: new Map(), assets: new Map(), nextId: 100, log: [], failCreate: false };
globalThis.fetch = async (url, o = {}) => {
  const u = new URL(url), method = o.method || 'GET'; gh.log.push(`${method} ${u.host}${u.pathname}${u.search}`);
  let m;
  if ((m = u.pathname.match(/^\/repos\/o\/r\/releases\/tags\/(.+)$/))) { const r = gh.releases.get(m[1]); return r ? Response.json(r) : new Response('{}', { status: 404 }); }
  if (u.pathname === '/repos/o/r/releases' && method === 'POST') {
    if (gh.failCreate) return new Response('{"message":"Resource not accessible"}', { status: 403 });
    const b = JSON.parse(o.body); const r = { id: 9, tag_name: b.tag_name, upload_url: 'https://uploads.github.com/repos/o/r/releases/9/assets{?name,label}' };
    assert.equal(b.prerelease, true); gh.releases.set(b.tag_name, r); return Response.json(r, { status: 201 });
  }
  if (u.host === 'uploads.github.com' && method === 'POST') {
    const id = gh.nextId++, name = u.searchParams.get('name'), ct = new Headers(o.headers).get('content-type');
    const a = { id, name, label: u.searchParams.get('label'), size: o.body.length, content_type: ct, browser_download_url: `https://github.com/o/r/releases/download/stellio-media-x/${name}` };
    a.browser_download_url = a.browser_download_url.replace('stellio-media-x', [...gh.releases.keys()][0]); gh.assets.set(id, a); return Response.json(a, { status: 201 });
  }
  if ((m = u.pathname.match(/^\/repos\/o\/r\/releases\/assets\/(\d+)$/))) { const a = gh.assets.get(Number(m[1])); return a ? Response.json(a) : new Response('{}', { status: 404 }); }
  if (u.pathname === '/repos/o/r/issues' && method === 'POST') { gh.issue = JSON.parse(o.body); return Response.json({ number: 7, html_url: 'https://github.com/o/r/issues/7' }, { status: 201 }); }
  throw new Error('appel inattendu ' + method + ' ' + url);
};

// capacités : sans R2, le relais annonce la release GitHub ; « off » désactive
let j = await (await worker.fetch(req('/'), env)).json();
assert.equal(j.media, true); assert.equal(j.storage, 'release');
assert.equal((await (await worker.fetch(req('/'), { ...env, MEDIA_STORAGE: 'off' })).json()).media, false);
assert.equal((await (await worker.fetch(req('/'), { GITHUB_REPO: 'o/r' })).json()).media, false);

// dépôt : la release du mois est créée une seule fois
let r = await worker.fetch(up(png, 'Ma capture [1].png'), env); assert.equal(r.status, 201);
const img = await r.json(); assert.match(img.id, /^gh-\d+$/); assert.equal(img.kind, 'image'); assert.match(img.url, /\/releases\/download\/stellio-media-\d{4}-\d{2}\/[0-9a-f]{32}\.png$/);
r = await worker.fetch(up(webm, 'clip.webm'), env); assert.equal(r.status, 201); const vid = await r.json(); assert.equal(vid.kind, 'video'); assert.match(vid.url, /\.webm$/);
assert.equal(gh.log.filter((l) => l === 'POST api.github.com/repos/o/r/releases').length, 1);
assert.equal((await worker.fetch(up(new TextEncoder().encode('<svg xmlns="http://www.w3.org/2000/svg"></svg>'), 'x.svg'), env)).status, 415);

// issue : liens repris depuis GitHub, jamais depuis l'expéditeur
const issue = (media) => req('/issue', { method: 'POST', body: JSON.stringify({ type: 'bug', title: 'Un titre ok', description: 'Description suffisante', consent: true, website: '', media }) });
r = await worker.fetch(issue([{ id: img.id, url: 'https://evil.test/x.png' }, { id: vid.id }]), env); assert.equal(r.status, 201);
const body = gh.issue.body;
assert.ok(body.includes(`](${img.url})`) && body.includes('![') && body.includes(`(${vid.url})`) && !body.includes('evil.test'), body);
assert.equal((await worker.fetch(issue([{ id: 'gh-99999' }]), env)).status, 400);               // pièce inexistante
assert.equal((await worker.fetch(issue([{ id: 'a'.repeat(32) }]), env)).status, 400);           // identifiant R2 refusé ici
gh.assets.set(500, { id: 500, name: 'autre-fichier.zip', label: 'x', size: 1, content_type: 'application/zip', browser_download_url: 'https://github.com/o/r/releases/download/v1/autre-fichier.zip' });
assert.equal((await worker.fetch(issue([{ id: 'gh-500' }]), env)).status, 400);                 // une pièce de release qui n'est pas la nôtre

// jeton sans droit sur les releases : erreur claire, pas de plantage
gh.releases.clear(); gh.failCreate = true;
r = await worker.fetch(up(png, 'a.png'), env); assert.equal(r.status, 502); { const j2 = await r.json(); assert.equal(j2.error, 'github_error'); assert.equal(j2.step, 'release'); assert.match(j2.why, /release create 403 Resource not accessible/); }
console.log('relay release OK');
