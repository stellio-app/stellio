// Vérifie relay/worker.js avec une GitHub App (JWT RS256 → jeton d'installation) et un faux GitHub. Aucun accès réseau.
import assert from 'node:assert/strict';
import { webcrypto as crypto } from 'node:crypto';
import worker from '../relay/worker.js';

let kp = await crypto.subtle.generateKey({ name: 'RSASSA-PKCS1-v1_5', modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]), hash: 'SHA-256' }, true, ['sign', 'verify']);
const der = Buffer.from(await crypto.subtle.exportKey('pkcs8', kp.privateKey)).toString('base64');
const pem = `-----BEGIN PRIVATE KEY-----\n${der.match(/.{1,64}/g).join('\n')}\n-----END PRIVATE KEY-----\n`;
const env = { GITHUB_APP_ID: '12345', GITHUB_INSTALLATION_ID: '678', GITHUB_APP_PRIVATE_KEY: pem, MANAGE_SECRET: 'm', GITHUB_REPO: 'o/r' };
const req = (path, body) => new Request('https://relay.test' + path, { method: 'POST', body: JSON.stringify(body) });
const png = new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 13, 1, 2, 3, 4]);

let tokenCalls = 0, issues = [], assetsAuth = [], failToken = false;
const b64 = (s) => Buffer.from(s.replace(/-/g, '+').replace(/_/g, '/'), 'base64');
globalThis.fetch = async (url, o = {}) => {
  const u = new URL(url), auth = new Headers(o.headers).get('authorization') || '', method = o.method || 'GET';
  if (u.pathname === '/app/installations/678/access_tokens') {
    tokenCalls++; if (failToken) return new Response('{}', { status: 401 });
    const [h, p, sig] = auth.replace('Bearer ', '').split('.');
    assert.equal(JSON.parse(b64(h)).alg, 'RS256'); const pl = JSON.parse(b64(p)); assert.equal(pl.iss, '12345'); assert.ok(pl.exp - pl.iat <= 660);
    assert.ok(await crypto.subtle.verify('RSASSA-PKCS1-v1_5', kp.publicKey, b64(sig), new TextEncoder().encode(`${h}.${p}`)), 'signature JWT');
    return Response.json({ token: 'ghs_install', expires_at: new Date(Date.now() + 3600e3).toISOString() }, { status: 201 });
  }
  assert.equal(auth, 'Bearer ghs_install', `${method} ${url}`);              // tout le reste utilise le jeton d'installation
  if (u.pathname === '/repos/o/r/issues' && method === 'POST') { issues.push(JSON.parse(o.body)); return Response.json({ number: 22, html_url: 'https://github.com/o/r/issues/22' }, { status: 201 }); }
  if (u.pathname.startsWith('/repos/o/r/releases/tags/')) return new Response('{}', { status: 404 });
  if (u.pathname === '/repos/o/r/releases' && method === 'POST') return Response.json({ id: 9, upload_url: 'https://uploads.github.com/repos/o/r/releases/9/assets{?name,label}' }, { status: 201 });
  if (u.host === 'uploads.github.com') { assetsAuth.push(auth); return Response.json({ id: 77, name: u.searchParams.get('name'), browser_download_url: `https://github.com/o/r/releases/download/stellio-media-2026-12/${u.searchParams.get('name')}` }, { status: 201 }); }
  throw new Error('appel inattendu ' + method + ' ' + url);
};

const body = { type: 'bug', title: 'Un titre ok', description: 'Description suffisante', consent: true, website: '' };
let r = await worker.fetch(req('/issue', body), env); assert.equal(r.status, 201);
const j = await r.json(); assert.equal(j.number, 22); assert.match(j.manage_token, /^[0-9a-f]{64}$/);
await worker.fetch(req('/issue', body), env);
assert.equal(tokenCalls, 1, 'le jeton d\'installation est réutilisé');
// lien de gestion signé avec MANAGE_SECRET : identique à HMAC-SHA256("issue:22")
const key = await crypto.subtle.importKey('raw', new TextEncoder().encode('m'), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
assert.equal(j.manage_token, Buffer.from(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode('issue:22'))).toString('hex'));
// pièces jointes via l'App
assert.equal((await (await worker.fetch(new Request('https://relay.test/'), env)).json()).storage, 'release');
r = await worker.fetch(new Request('https://relay.test/media', { method: 'POST', body: png, headers: { 'content-length': String(png.length), 'X-Media-Name': 'a.png' } }), env);
assert.equal(r.status, 201); assert.equal(assetsAuth[0], 'Bearer ghs_install');
// clé illisible ou refus de GitHub : erreur propre, jamais d'exception
failToken = true; appCacheReset();
function appCacheReset() { /* le cache est interne : on force l'expiration en avançant l'horloge */ const real = Date.now; Date.now = () => real() + 4 * 3600e3; globalThis.__restore = () => { Date.now = real; }; }
r = await worker.fetch(req('/issue', body), env); assert.equal(r.status, 502);
assert.equal((await worker.fetch(req('/issue', body), { ...env, GITHUB_APP_PRIVATE_KEY: 'pas une clé' })).status, 502); globalThis.__restore();
assert.equal((await worker.fetch(req('/issue', body), { GITHUB_REPO: 'o/r', MANAGE_SECRET: 'm' })).status, 500);   // aucune authentification configurée
// clé au format PKCS#1 (celui du fichier .pem téléchargé sur GitHub) : acceptée telle quelle
import { generateKeyPairSync, createPublicKey } from 'node:crypto';
const pair = generateKeyPairSync('rsa', { modulusLength: 2048, privateKeyEncoding: { type: 'pkcs1', format: 'pem' }, publicKeyEncoding: { type: 'spki', format: 'der' } });
assert.match(pair.privateKey, /BEGIN RSA PRIVATE KEY/);
kp = { ...kp, publicKey: await crypto.subtle.importKey('spki', pair.publicKey, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']) };
failToken = false; tokenCalls = 0; const real2 = Date.now; Date.now = () => real2() + 8 * 3600e3;                     // expire le jeton en cache
r = await worker.fetch(req('/issue', body), { ...env, GITHUB_APP_PRIVATE_KEY: pair.privateKey }); assert.equal(r.status, 201); assert.equal(tokenCalls, 1);
Date.now = real2;
// un ancien GITHUB_TOKEN resté dans les secrets ne doit pas passer avant la GitHub App
globalThis.fetch = async (url, o = {}) => {
  const u = new URL(url), auth = new Headers(o.headers).get('authorization') || '';
  if (u.pathname.endsWith('/access_tokens')) return Response.json({ token: 'ghs_install', expires_at: new Date(Date.now() + 3600e3).toISOString() }, { status: 201 });
  assert.equal(auth, 'Bearer ghs_install', 'la GitHub App doit être préférée au jeton personnel');
  return Response.json({ number: 5, html_url: 'https://github.com/o/r/issues/5' }, { status: 201 });
};
{ const real3 = Date.now; Date.now = () => real3() + 20 * 3600e3;
  assert.equal((await worker.fetch(req('/issue', body), { ...env, GITHUB_TOKEN: 'ghp_ancien' })).status, 201); Date.now = real3; }
console.log('relay app OK');
