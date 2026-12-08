// Nettoyage des pièces jointes à la suppression d'une issue (webhook signé). Faux GitHub, aucun accès réseau.
import assert from 'node:assert/strict';
import { createHmac } from 'node:crypto';
import worker from '../relay/worker.js';
const env = { GITHUB_TOKEN: 't', MANAGE_SECRET: 's', GITHUB_REPO: 'o/main', MEDIA_REPO: 'o/media', WEBHOOK_SECRET: 'whs' };
const n = new Date(), cur = `stellio-media-${n.getUTCFullYear()}-${String(n.getUTCMonth() + 1).padStart(2, '0')}`;
const OLD = 'stellio-media-2020-01';
const f = (c) => c.repeat(32);
const rels = { [OLD]: { id: 1, assets: [{ id: 11, name: f('a') + '.png' }, { id: 12, name: f('b') + '.mp4' }] }, [cur]: { id: 2, assets: [{ id: 21, name: f('c') + '.png' }, { id: 22, name: f('d') + '.png' }] } };
const log = [];
globalThis.fetch = async (url, o = {}) => {
  const u = new URL(url), m = o.method || 'GET'; log.push(`${m} ${u.pathname}`);
  assert.ok(!u.pathname.startsWith('/repos/o/main/'), 'le dépôt principal ne doit pas être touché : ' + u.pathname);
  let x;
  if ((x = u.pathname.match(/^\/repos\/o\/media\/releases\/tags\/(.+)$/))) return rels[x[1]] ? Response.json({ id: rels[x[1]].id, tag_name: x[1] }) : new Response('{}', { status: 404 });
  if ((x = u.pathname.match(/^\/repos\/o\/media\/releases\/(\d+)\/assets$/))) return Response.json(Object.values(rels).find((r) => r.id == x[1]).assets);
  if ((x = u.pathname.match(/^\/repos\/o\/media\/releases\/assets\/(\d+)$/)) && m === 'DELETE') { for (const r of Object.values(rels)) r.assets = r.assets.filter((a) => a.id != x[1]); return new Response(null, { status: 204 }); }
  if ((x = u.pathname.match(/^\/repos\/o\/media\/releases\/(\d+)$/)) && m === 'DELETE') { for (const k of Object.keys(rels)) if (rels[k].id == x[1]) delete rels[k]; return new Response(null, { status: 204 }); }
  if (u.pathname.startsWith('/repos/o/media/git/refs/tags/') && m === 'DELETE') return new Response(null, { status: 204 });
  throw new Error('appel inattendu ' + m + ' ' + url);
};
const link = (tag, name) => `![x](https://github.com/o/media/releases/download/${tag}/${name})`;
const body = (...l) => ['desc', '', ...l, '---', '_Envoyé depuis Stellio_'].join('\n');
const send = (payload, { event = 'issues', secret = 'whs', sig } = {}) => {
  const raw = JSON.stringify(payload);
  return worker.fetch(new Request('https://relay.test/webhook', { method: 'POST', body: raw, headers: { 'X-GitHub-Event': event, 'X-Hub-Signature-256': sig || 'sha256=' + createHmac('sha256', secret).update(raw).digest('hex') } }), env);
};
const ev = (action, b, repo = 'o/main') => ({ action, repository: { full_name: repo }, issue: { number: 5, body: b } });

// signature fausse / absente / secret non réglé
assert.equal((await send(ev('deleted', body()), { secret: 'autre' })).status, 401);
assert.equal((await send(ev('deleted', body()), { sig: 'sha256=zz' })).status, 401);
assert.equal((await worker.fetch(new Request('https://relay.test/webhook', { method: 'POST', body: '{}' }), env)).status, 401);
assert.equal((await worker.fetch(new Request('https://relay.test/webhook', { method: 'POST', body: '{}' }), { ...env, WEBHOOK_SECRET: undefined })).status, 503);
assert.equal(log.length, 0, 'aucun appel GitHub sans signature valide');
// ping
assert.deepEqual(await (await send({ zen: 'x' }, { event: 'ping' })).json(), { ok: true, pong: true });
// ignorés : autre action, autre dépôt, autre événement, issue qui ne vient pas de Stellio, fermeture (option off)
for (const [p, e] of [[ev('opened', body(link(OLD, f('a') + '.png'))), 'issues'], [ev('deleted', body(link(OLD, f('a') + '.png')), 'x/autre'), 'issues'], [ev('deleted', body(link(OLD, f('a') + '.png'))), 'issue_comment'], [ev('closed', body(link(OLD, f('a') + '.png'))), 'issues'], [{ ...ev('deleted', ''), issue: { body: link(OLD, f('a') + '.png') } }, 'issues']]) {
  const j = await (await send(p, { event: e })).json(); assert.equal(j.ignored, true);
}
assert.equal(log.length, 0);
// suppression : seuls les fichiers cités partent ; liens étrangers (autre dépôt / autre nom) ignorés
const evil = 'https://github.com/o/autre/releases/download/' + OLD + '/' + f('b') + '.mp4';
let j = await (await send(ev('deleted', body(link(OLD, f('a') + '.png'), evil, link(OLD, '../x.png'), link('v1.3.0', f('b') + '.png'))))).json();
assert.deepEqual(j, { ok: true, deleted: 1, releases_removed: 0, errors: 0 });
assert.deepEqual(rels[OLD].assets.map((a) => a.id), [12]);
// dernier fichier d'une ancienne release : la release disparaît ; celle du mois en cours reste même vide
j = await (await send(ev('deleted', body(link(OLD, f('b') + '.mp4'), link(cur, f('c') + '.png'), link(cur, f('d') + '.png'))))).json();
assert.deepEqual(j, { ok: true, deleted: 3, releases_removed: 1, errors: 0 });
assert.ok(!rels[OLD] && rels[cur] && rels[cur].assets.length === 0);
assert.ok(log.includes('DELETE /repos/o/media/git/refs/tags/' + OLD));
// fermeture : seulement si MEDIA_CLEAN_ON_CLOSE=1
rels[OLD] = { id: 1, assets: [{ id: 11, name: f('a') + '.png' }] };
env.MEDIA_CLEAN_ON_CLOSE = '1';
j = await (await send(ev('closed', body(link(OLD, f('a') + '.png'))))).json();
assert.equal(j.deleted, 1);
console.log('relay cleanup OK');
