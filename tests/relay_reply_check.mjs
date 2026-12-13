import assert from 'node:assert/strict';
import worker from '../relay/worker.js';

const env = { GITHUB_TOKEN: 'ghp_x', MANAGE_SECRET: 'm', GITHUB_REPO: 'o/r' };
const req = (path, body) => new Request('https://relay.test' + path, { method: 'POST', body: JSON.stringify(body) });
const key = await crypto.subtle.importKey('raw', new TextEncoder().encode('m'), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
const tok = async (n) => Buffer.from(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode('issue:' + n))).toString('hex');
let comments = [];
globalThis.fetch = async (url, o = {}) => {
  const u = new URL(url);
  if (u.pathname === '/repos/o/r/issues/7/comments' && o.method === 'POST') { comments.push(JSON.parse(o.body).body); return Response.json({ id: 1, created_at: '2026-12-13T10:00:00Z' }, { status: 201 }); }
  throw new Error('appel inattendu ' + url);
};
assert.equal((await (await worker.fetch(new Request('https://relay.test/'), env)).json()).comment, true);
let r = await worker.fetch(req('/issue/comment', { number: 7, manage_token: await tok(7), body: 'Merci @octocat, voici plus de détails' }), env);
assert.equal(r.status, 201);
assert.ok(comments[0].startsWith('<!-- stellio-author -->\n**Réponse de l\'auteur de la demande** (envoyée depuis Stellio) :\n\nMerci @​octocat'));
assert.equal((await worker.fetch(req('/issue/comment', { number: 7, manage_token: await tok(8), body: 'x' }), env)).status, 403);
assert.equal((await worker.fetch(req('/issue/comment', { number: 7, manage_token: 'zz', body: 'x' }), env)).status, 403);
r = await worker.fetch(req('/issue/comment', { number: 7, manage_token: await tok(7), body: '   ' }), env);
assert.equal(r.status, 400);
comments = [];
r = await worker.fetch(req('/issue/comment', { number: 7, manage_token: await tok(7), body: 'a'.repeat(5000) }), env);
assert.equal(r.status, 201); assert.ok(comments[0].length < 4300);
console.log('relay reply OK');
