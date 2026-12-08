// Les pièces jointes vont dans MEDIA_REPO (dépôt à part) ; les issues restent dans GITHUB_REPO. Faux GitHub, aucun accès réseau.
import assert from 'node:assert/strict';
import worker from '../relay/worker.js';
const png = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 13, 1, 2, 3, 4]);
const env = { GITHUB_TOKEN: 't', MANAGE_SECRET: 's', GITHUB_REPO: 'o/main', MEDIA_REPO: 'o/media' };
const calls = []; const assets = new Map(); let rel = null, issue = null;
globalThis.fetch = async (url, o = {}) => {
  const u = new URL(url), m = o.method || 'GET'; calls.push(`${m} ${u.pathname}`);
  if (u.pathname.startsWith('/repos/o/main/releases')) throw new Error('le dépôt principal ne doit recevoir aucune release : ' + u.pathname);
  if (u.pathname.startsWith('/repos/o/media/releases/tags/')) return rel ? Response.json(rel) : new Response('{}', { status: 404 });
  if (u.pathname === '/repos/o/media/releases' && m === 'POST') { rel = { id: 3, tag_name: JSON.parse(o.body).tag_name, upload_url: 'https://uploads.github.com/repos/o/media/releases/3/assets{?name,label}' }; return Response.json(rel, { status: 201 }); }
  if (u.host === 'uploads.github.com') { assert.ok(u.pathname.startsWith('/repos/o/media/')); const a = { id: 9, name: u.searchParams.get('name'), label: 'x', size: 16, content_type: 'image/png', browser_download_url: `https://github.com/o/media/releases/download/${rel.tag_name}/${u.searchParams.get('name')}` }; assets.set(9, a); return Response.json(a, { status: 201 }); }
  if (u.pathname === '/repos/o/media/releases/assets/9') return Response.json(assets.get(9));
  if (u.pathname === '/repos/o/main/issues' && m === 'POST') { issue = JSON.parse(o.body); return Response.json({ number: 1, html_url: 'https://github.com/o/main/issues/1' }, { status: 201 }); }
  throw new Error('appel inattendu ' + m + ' ' + url);
};
let r = await worker.fetch(new Request('https://relay.test/media', { method: 'POST', body: png, headers: { 'content-length': '16', 'X-Media-Name': 'a.png' } }), env);
assert.equal(r.status, 201); const a = await r.json(); assert.match(a.url, /github\.com\/o\/media\/releases\/download\/stellio-media-/);
r = await worker.fetch(new Request('https://relay.test/issue', { method: 'POST', body: JSON.stringify({ type: 'bug', title: 'Un titre ok', description: 'Description suffisante', consent: true, website: '', media: [{ id: a.id }] }) }), env);
assert.equal(r.status, 201); assert.ok(issue.body.includes(a.url));
assert.equal((await (await worker.fetch(new Request('https://relay.test/'), env)).json()).storage, 'release');
console.log('relay mediarepo OK');
