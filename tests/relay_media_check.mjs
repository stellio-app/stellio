// Vérifie relay/worker.js avec un faux bucket R2 et un faux GitHub (aucun accès réseau). Lancé par tests/test_v132_relay_media.py.
import assert from 'node:assert/strict';
import worker from '../relay/worker.js';

class FakeR2 {
  constructor() { this.m = new Map(); }
  async put(k, v, o) { this.m.set(k, { v: new Uint8Array(v), o }); }
  async head(k) { const e = this.m.get(k); return e && { size: e.v.length, customMetadata: e.o.customMetadata, httpMetadata: e.o.httpMetadata }; }
  async get(k, opt) {
    const e = this.m.get(k); if (!e) return null;
    const base = { size: e.v.length, httpMetadata: e.o.httpMetadata, httpEtag: '"x"' };
    const r = opt && opt.range && opt.range.get ? opt.range.get('range') : null;
    if (r) {
      const [a, b] = r.replace('bytes=', '').split('-');
      const start = Number(a), end = b ? Number(b) : e.v.length - 1;
      return { ...base, range: { offset: start, length: end - start + 1 }, body: e.v.slice(start, end + 1) };
    }
    return { ...base, body: e.v };
  }
}
const png = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 13, 1, 2, 3, 4]);
const mp4 = new Uint8Array([0, 0, 0, 24, 0x66, 0x74, 0x79, 0x70, 0x69, 0x73, 0x6f, 0x6d, 1, 2, 3, 4]);
const svg = new TextEncoder().encode('<svg xmlns="http://www.w3.org/2000/svg"><script>1</script></svg>');
const env = () => ({ GITHUB_TOKEN: 't', HMAC_SECRET: 's', GITHUB_REPO: 'o/r', MEDIA: new FakeR2() });
const req = (path, o = {}) => new Request('https://relay.test' + path, o);
const up = (path, bytes, name) => req(path, { method: 'POST', body: bytes, headers: { 'content-length': String(bytes.length), 'X-Media-Name': encodeURIComponent(name) } });

// capacités
let e = env();
let j = await (await worker.fetch(req('/'), e)).json();
assert.equal(j.media, true);
assert.equal((await (await worker.fetch(req('/'), { ...e, MEDIA: undefined, MEDIA_STORAGE: 'off' })).json()).media, false);

// dépôt image + vidéo
let r = await worker.fetch(up('/media', png, 'Ma capture [1].png'), e); assert.equal(r.status, 201);
const img = await r.json(); assert.match(img.id, /^[0-9a-f]{32}$/); assert.equal(img.kind, 'image'); assert.ok(!/[\[\]]/.test(img.name), img.name);
r = await worker.fetch(up('/media', mp4, 'clip.mp4'), e); assert.equal(r.status, 201);
const vid = await r.json(); assert.equal(vid.kind, 'video');

// refus : SVG, trop gros, sans longueur
assert.equal((await worker.fetch(up('/media', svg, 'x.svg'), e)).status, 415);
const big = new Uint8Array(9 * 1024 * 1024); big.set(png);
assert.equal((await worker.fetch(up('/media', big, 'big.png'), e)).status, 413);
assert.equal((await worker.fetch(up('/media', new Uint8Array(41 * 1024 * 1024), 'v.mp4'), e)).status, 413);
assert.equal((await worker.fetch(up('/media', png, 'a.png'), { ...e, MEDIA: undefined, MEDIA_STORAGE: 'off' })).status, 501);

// lecture publique : en-têtes de sécurité, plage d'octets
r = await worker.fetch(req('/m/' + img.id), e);
assert.equal(r.status, 200); assert.equal(r.headers.get('content-type'), 'image/png');
assert.equal(r.headers.get('x-content-type-options'), 'nosniff'); assert.match(r.headers.get('content-security-policy'), /sandbox/);
assert.deepEqual(new Uint8Array(await r.arrayBuffer()), png);
r = await worker.fetch(req('/m/' + vid.id, { headers: { range: 'bytes=4-7' } }), e);
assert.equal(r.status, 206); assert.equal(r.headers.get('content-range'), 'bytes 4-7/16');
assert.equal((await worker.fetch(req('/m/' + 'f'.repeat(32)), e)).status, 404);
assert.equal((await worker.fetch(req('/m/pas-un-identifiant'), e)).status, 404);

// issue avec pièces jointes : seuls nos fichiers sont repris
const calls = [];
globalThis.fetch = async (url, o) => { calls.push({ url, body: JSON.parse(o.body) }); return new Response(JSON.stringify({ number: 7, html_url: 'https://github.com/o/r/issues/7' }), { status: 201 }); };
const issue = (media) => req('/issue', { method: 'POST', body: JSON.stringify({ type: 'bug', title: 'Un titre ok', description: 'Description suffisante', consent: true, website: '', media }) });
r = await worker.fetch(issue([{ id: img.id }, { id: vid.id }]), e);
assert.equal(r.status, 201);
const body = calls[0].body.body;
assert.ok(body.includes(`![${img.name}](https://relay.test/m/${img.id})`), body);
assert.ok(body.includes(`[clip.mp4 (1 Ko)](https://relay.test/m/${vid.id})`), body);
assert.equal((await worker.fetch(issue([{ id: 'zz' }]), e)).status, 400);
assert.equal((await worker.fetch(issue([{ id: 'a'.repeat(32) }]), e)).status, 400);                // absent du bucket
assert.equal((await worker.fetch(issue(Array(6).fill({ id: img.id })), e)).status, 400);           // plus de 5
assert.equal((await worker.fetch(issue([{ id: img.id }]), { ...e, MEDIA: undefined, MEDIA_STORAGE: 'off' })).status, 400);
calls.length = 0;
r = await worker.fetch(issue(undefined), e); assert.equal(r.status, 201);                          // sans pièce jointe : comme avant
assert.ok(!calls[0].body.body.includes('Pièces jointes'));
console.log('relay media OK');
