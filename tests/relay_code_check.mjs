import assert from 'node:assert/strict';
import worker from '../relay/worker.js';

const env = { GITHUB_TOKEN: 'ghp_x', MANAGE_SECRET: 'm', GITHUB_REPO: 'o/r' };
const req = (path, body) => new Request('https://relay.test' + path, { method: 'POST', body: JSON.stringify(body) });
let issues = [];
globalThis.fetch = async (url, o = {}) => {
  if (new URL(url).pathname === '/repos/o/r/issues') { issues.push(JSON.parse(o.body)); return Response.json({ number: 9, html_url: 'https://github.com/o/r/issues/9' }, { status: 201 }); }
  throw new Error('appel inattendu ' + url);
};
const base = { type: 'bug', title: 'Un titre ok', description: 'Description suffisante', consent: true, website: '' };

const caps = await (await worker.fetch(new Request('https://relay.test/'), env)).json();
assert.equal(caps.code, true); assert.equal(caps.max_code_total, 30000); assert.equal(caps.max_code_blocks, 3);

const tricky = "@app.route('/x')\ndef f():\n\treturn '''```\nfence```'''  \n\n    indented   \r\nfin sans retour";
let r = await worker.fetch(req('/issue', { ...base, code: [{ name: 'fix <b>.py', lang: 'Python', content: tricky }] }), env);
assert.equal(r.status, 201);
const body = issues[0].body;
assert.ok(body.includes('````python\n' + tricky + '\n````'), 'code recopié à l\'identique dans une clôture plus longue que ses propres ```');
assert.ok(body.includes('fix _b_.py (python) · 7 lignes'));
assert.ok(!body.includes('@​app.route'), 'le code n\'est pas modifié par la neutralisation des mentions');
assert.ok(body.indexOf('**Code joint**') > body.indexOf('Description suffisante'));

for (const bad of [[{ content: '' }], [{ content: 'x', lang: 'py thon!' }], 'oups', [{ content: 'a' }, { content: 'a' }, { content: 'a' }, { content: 'a' }], [null]]) {
  assert.equal((await worker.fetch(req('/issue', { ...base, code: bad }), env)).status, 400, JSON.stringify(bad));
}
r = await worker.fetch(req('/issue', { ...base, code: [{ content: 'x'.repeat(30001) }] }), env);
assert.equal(r.status, 400); assert.equal((await r.json()).error, 'code_too_large');
issues = [];
r = await worker.fetch(req('/issue', { ...base, code: [{ content: 'x'.repeat(15000), name: 'a' }, { content: 'y'.repeat(15000), name: 'b' }] }), env);
assert.equal(r.status, 201); assert.ok(issues[0].body.length < 65000);
r = await worker.fetch(req('/issue', base), env); assert.equal(r.status, 201); assert.ok(!issues.at(-1).body.includes('Code joint'));
console.log('relay code OK');
