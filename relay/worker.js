
const TYPES = {
  bug:         { prefix: '[Bug]',         label: 'bug' },
  idea:        { prefix: '[Idée]',        label: 'enhancement' },
  improvement: { prefix: '[Amélioration]', label: 'enhancement' },
  question:    { prefix: '[Question]',    label: 'question' },
};
const LIMITS = { titleMin: 5, titleMax: 120, descMin: 10, descMax: 6000, shortField: 80 };
const COMMENT = { max: 4000 };
const AUTHOR_MARK = '<!-- stellio-author -->';
const CODE = { maxBlocks: 3, maxTotal: 30000, maxName: 60 };
const CODE_LANG = /^[a-z0-9+#._-]{0,20}$/i;
const MEDIA = { maxImage: 8 * 1024 * 1024, maxVideo: 40 * 1024 * 1024, maxFiles: 5 };
const MEDIA_ID = /^[0-9a-f]{32}$/;
const RELEASE_ID = /^gh-(\d{1,12})$/;
const ASSET_NAME = /^[0-9a-f]{32}\.(png|jpg|gif|webp|mp4|mov|webm)$/;
const EXT = { 'image/png': 'png', 'image/jpeg': 'jpg', 'image/gif': 'gif', 'image/webp': 'webp', 'video/mp4': 'mp4', 'video/quicktime': 'mov', 'video/webm': 'webm' };
const mediaRepo = (env) => env.MEDIA_REPO || env.GITHUB_REPO;
const mediaBackend = (env) => (env.MEDIA ? 'r2' : (hasAuth(env) && mediaRepo(env) && env.MEDIA_STORAGE !== 'off' ? 'release' : null));

function sniffMedia(b) {
  const at = (i, ...v) => v.every((x, k) => b[i + k] === x);
  const ascii = (i, t) => [...t].every((c, k) => b[i + k] === c.charCodeAt(0));
  if (b.length < 12) return null;
  if (at(0, 0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a)) return { kind: 'image', type: 'image/png' };
  if (at(0, 0xff, 0xd8, 0xff)) return { kind: 'image', type: 'image/jpeg' };
  if (ascii(0, 'GIF87a') || ascii(0, 'GIF89a')) return { kind: 'image', type: 'image/gif' };
  if (ascii(0, 'RIFF') && ascii(8, 'WEBP')) return { kind: 'image', type: 'image/webp' };
  if (ascii(4, 'ftyp')) return { kind: 'video', type: ascii(8, 'qt') ? 'video/quicktime' : 'video/mp4' };
  if (at(0, 0x1a, 0x45, 0xdf, 0xa3)) return { kind: 'video', type: 'video/webm' };
  return null;
}
const randomId = () => toHex(crypto.getRandomValues(new Uint8Array(16)));
const mediaName = (s) => clean(decodeURIComponent(String(s || '') || 'capture'), 80).replace(/[\[\]()<>`|\\]/g, '_') || 'capture';
const humanSize = (n) => (n >= 1048576 ? `${(n / 1048576).toFixed(1)} Mo` : `${Math.max(1, Math.round(n / 1024))} Ko`);

const hasApp = (env) => !!(env.GITHUB_APP_ID && env.GITHUB_INSTALLATION_ID && env.GITHUB_APP_PRIVATE_KEY);
const hasAuth = (env) => !!(hasApp(env) || env.GITHUB_TOKEN);
const manageSecret = (env) => env.MANAGE_SECRET || env.HMAC_SECRET;
const b64url = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
function pkcs1ToPkcs8(k) {
  const len = (n) => (n < 128 ? [n] : n < 256 ? [0x81, n] : [0x82, n >> 8, n & 255]);
  const octets = [0x04, ...len(k.length)];
  const algo = [0x30, 0x0d, 0x06, 0x09, 0x2a, 0x86, 0x48, 0x86, 0xf7, 0x0d, 0x01, 0x01, 0x01, 0x05, 0x00];
  const body = [0x02, 0x01, 0x00, ...algo, ...octets];
  const total = body.length + k.length;
  return Uint8Array.from([0x30, ...len(total), ...body, ...k]);
}
const appCache = { token: null, exp: 0 };
async function appToken(env) {
  const now = Math.floor(Date.now() / 1000);
  if (appCache.token && appCache.exp - 120 > now) return appCache.token;
  const pem = String(env.GITHUB_APP_PRIVATE_KEY).replace(/\\n/g, '\n');
  const isP8 = /BEGIN PRIVATE KEY/.test(pem), isP1 = /BEGIN RSA PRIVATE KEY/.test(pem);
  if (!isP8 && !isP1) throw new Error('private key must be PEM (BEGIN PRIVATE KEY or BEGIN RSA PRIVATE KEY)');
  let der = Uint8Array.from(atob(pem.replace(/-----[^-]+-----|\s/g, '')), (c) => c.charCodeAt(0));
  if (isP1) der = pkcs1ToPkcs8(der);
  const key = await crypto.subtle.importKey('pkcs8', der, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['sign']);
  const enc = (o) => b64url(new TextEncoder().encode(JSON.stringify(o)));
  const unsigned = `${enc({ alg: 'RS256', typ: 'JWT' })}.${enc({ iat: now - 60, exp: now + 540, iss: String(env.GITHUB_APP_ID) })}`;
  const jwt = `${unsigned}.${b64url(await crypto.subtle.sign('RSASSA-PKCS1-v1_5', key, new TextEncoder().encode(unsigned)))}`;
  const r = await fetch(`https://api.github.com/app/installations/${env.GITHUB_INSTALLATION_ID}/access_tokens`, {
    method: 'POST', headers: { 'Authorization': `Bearer ${jwt}`, 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'Stellio-Issue-Relay' },
  });
  if (r.status !== 201) throw new Error(`app token ${r.status}`);
  const j = await r.json();
  appCache.token = j.token; appCache.exp = Math.floor(Date.parse(j.expires_at) / 1000) || now + 3000;
  return appCache.token;
}
const GH_HEADERS = async (env) => ({
  'Authorization': `Bearer ${hasApp(env) ? await appToken(env) : env.GITHUB_TOKEN}`,
  'Accept': 'application/vnd.github+json',
  'X-GitHub-Api-Version': '2022-11-28',
  'User-Agent': 'Stellio-Issue-Relay',
  'Content-Type': 'application/json',
});

const json = (obj, status = 200) =>
  new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json; charset=utf-8' } });

const clean = (s, max) => String(s ?? '').replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, '').trim().slice(0, max);

const defang = (s) => s.replace(/@(?=[A-Za-z0-9_-])/g, '@\u200b');

const toHex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');

async function hmacKey(env) {
  return crypto.subtle.importKey('raw', new TextEncoder().encode(manageSecret(env)), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign', 'verify']);
}
async function manageToken(env, number) {
  const sig = await crypto.subtle.sign('HMAC', await hmacKey(env), new TextEncoder().encode(`issue:${number}`));
  return toHex(sig);
}
async function verifyManageToken(env, number, token) {
  if (!/^[0-9a-f]{64}$/.test(String(token || ''))) return false;
  const bytes = new Uint8Array(token.match(/../g).map((h) => parseInt(h, 16)));
  return crypto.subtle.verify('HMAC', await hmacKey(env), bytes, new TextEncoder().encode(`issue:${number}`));
}

function parseCode(raw) {
  if (raw === undefined || raw === null) return { blocks: [] };
  if (!Array.isArray(raw) || raw.length > CODE.maxBlocks) return { error: 'invalid_code' };
  const blocks = [];
  let total = 0;
  for (const b of raw) {
    if (!b || typeof b.content !== 'string' || !b.content.trim()) return { error: 'invalid_code' };
    const lang = String(b.lang || '');
    if (!CODE_LANG.test(lang)) return { error: 'invalid_code' };
    total += b.content.length;
    if (total > CODE.maxTotal) return { error: 'code_too_large' };
    const name = clean(b.name, CODE.maxName).replace(/[\[\]()<>`|\\&]/g, '_') || 'code';
    blocks.push({ name, lang: lang.toLowerCase(), content: b.content });
  }
  return { blocks };
}

function codeSection(blocks) {
  const lines = ['**Code joint**', ''];
  for (const b of blocks) {
    const runs = b.content.match(/`+/g) || [];
    const fence = '`'.repeat(Math.max(3, ...runs.map((r) => r.length + 1)));
    const count = b.content.split('\n').length;
    lines.push(`<details><summary>${b.name}${b.lang ? ` (${b.lang})` : ''} · ${count} ligne${count > 1 ? 's' : ''}</summary>`, '', fence + b.lang, b.content, fence, '', '</details>', '');
  }
  return lines;
}

function buildBody(p, typeKey, media = [], code = []) {
  const lines = [defang(p.description), ''];
  if (code.length) lines.push(...codeSection(code));
  if (media.length) {
    lines.push('**Pièces jointes**', '');
    for (const m of media) lines.push(m.kind === 'image' ? `![${m.name}](${m.url})` : `🎬 [${m.name} (${humanSize(m.size)})](${m.url})`, '');
  }
  lines.push('---');
  if (p.include_tech) {
    lines.push('<details><summary>Informations techniques</summary>', '');
    if (p.version) lines.push(`- Stellio : v${clean(p.version, 20)}`);
    if (p.os) lines.push(`- Système : ${clean(p.os, LIMITS.shortField)}`);
    if (p.lang) lines.push(`- Langue : ${clean(p.lang, 10)}`);
    lines.push(`- Type : ${typeKey}`, '', '</details>', '');
  }
  lines.push('_Envoyé depuis Stellio_');
  return lines.join('\n');
}

async function createIssue(request, env) {
  let p;
  try { p = await request.json(); } catch { return json({ error: 'invalid_json' }, 400); }
  if (p.website) return json({ error: 'rejected' }, 400);
  const type = TYPES[p.type];
  if (!type) return json({ error: 'invalid_type' }, 400);
  if (p.consent !== true) return json({ error: 'consent_required' }, 400);
  const title = clean(p.title, LIMITS.titleMax).replace(/\s+/g, ' ');
  const description = clean(p.description, LIMITS.descMax);
  if (title.length < LIMITS.titleMin) return json({ error: 'title_too_short' }, 400);
  if (description.length < LIMITS.descMin) return json({ error: 'description_too_short' }, 400);

  const parsedCode = parseCode(p.code);
  if (parsedCode.error) return json({ error: parsedCode.error }, 400);
  const media = [];
  if (Array.isArray(p.media) && p.media.length) {
    const backend = mediaBackend(env);
    if (!backend) return json({ error: 'media_not_configured' }, 400);
    if (p.media.length > MEDIA.maxFiles) return json({ error: 'too_many_media' }, 400);
    const origin = new URL(request.url).origin;
    for (const m of p.media) {
      const id = String(m && m.id || '');
      if (backend === 'r2') {
        if (!MEDIA_ID.test(id)) return json({ error: 'invalid_media' }, 400);
        const head = await env.MEDIA.head(id);
        if (!head) return json({ error: 'media_not_found' }, 400);
        media.push({ kind: head.customMetadata?.kind === 'video' ? 'video' : 'image', name: head.customMetadata?.name || 'capture', size: head.size, url: `${origin}/m/${id}` });
      } else {
        const mm = RELEASE_ID.exec(id);
        if (!mm) return json({ error: 'invalid_media' }, 400);
        const r = await fetch(`https://api.github.com/repos/${mediaRepo(env)}/releases/assets/${mm[1]}`, { headers: await GH_HEADERS(env) });
        if (!r.ok) return json({ error: 'media_not_found' }, 400);
        const a = await r.json();
        if (!ASSET_NAME.test(String(a.name || '')) || !String(a.browser_download_url || '').includes('/releases/download/stellio-media-')) return json({ error: 'invalid_media' }, 400);
        media.push({ kind: String(a.content_type || '').startsWith('video/') ? 'video' : 'image', name: clean(a.label, 80).replace(/[\[\]()<>`|\\]/g, '_') || 'capture', size: a.size, url: a.browser_download_url });
      }
    }
  }

  const res = await fetch(`https://api.github.com/repos/${env.GITHUB_REPO}/issues`, {
    method: 'POST',
    headers: await GH_HEADERS(env),
    body: JSON.stringify({
      title: `${type.prefix} ${defang(title)}`,
      body: buildBody({ ...p, description }, p.type, media, parsedCode.blocks),
      labels: [type.label, 'from-stellio'],
    }),
  });
  if (res.status !== 201) {
    console.log('GitHub error', res.status, await res.text());
    return json({ error: 'github_error', status: res.status }, 502);
  }
  const issue = await res.json();
  return json({ number: issue.number, url: issue.html_url, manage_token: await manageToken(env, issue.number) }, 201);
}

async function ghWhy(r) { try { return String((await r.clone().json()).message || '').slice(0, 90); } catch { return ''; } }
async function mediaRelease(env) {
  const d = new Date(), tag = `stellio-media-${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, '0')}`;
  const base = `https://api.github.com/repos/${mediaRepo(env)}/releases`;
  let r = await fetch(`${base}/tags/${tag}`, { headers: await GH_HEADERS(env) });
  if (r.status === 200) return r.json();
  if (r.status !== 404) throw new Error(`release lookup ${r.status} ${await ghWhy(r)}`);
  r = await fetch(base, { method: 'POST', headers: await GH_HEADERS(env), body: JSON.stringify({ tag_name: tag, name: `Pièces jointes des demandes ${tag.slice(14)}`, body: 'Fichiers joints aux demandes envoyées depuis Stellio. Ne pas supprimer cette release : les issues y renvoient.', prerelease: true, make_latest: 'false' }) });
  if (r.status === 201) return r.json();
  const failed = `release create ${r.status} ${await ghWhy(r)}`;
  r = await fetch(`${base}/tags/${tag}`, { headers: await GH_HEADERS(env) });
  if (r.status === 200) return r.json();
  throw new Error(failed);
}
async function uploadMediaRelease(env, bytes, kind, name) {
  let rel;
  try {
    try { rel = await mediaRelease(env); }
    catch (e) { if (!hasApp(env) || !/ 403 /.test(String(e && e.message))) throw e; appCache.token = null; rel = await mediaRelease(env); }
  } catch (e) { console.log('GitHub release error', String(e)); return json({ error: 'github_error', step: 'release', why: String(e && e.message || e).slice(0, 140) }, 502); }
  const file = `${randomId()}.${EXT[kind.type]}`;
  const r = await fetch(`${String(rel.upload_url).split('{')[0]}?name=${file}&label=${encodeURIComponent(name)}`, {
    method: 'POST', headers: { ...(await GH_HEADERS(env)), 'Content-Type': kind.type }, body: bytes,
  });
  if (r.status !== 201) { const why = await ghWhy(r); console.log('GitHub asset error', r.status, why); return json({ error: 'github_error', step: 'asset', status: r.status, why }, 502); }
  const a = await r.json();
  return json({ id: `gh-${a.id}`, url: a.browser_download_url, kind: kind.kind, name, size: bytes.length }, 201);
}

async function uploadMedia(request, env) {
  const backend = mediaBackend(env);
  if (!backend) return json({ error: 'media_not_configured' }, 501);
  const declared = Number(request.headers.get('content-length') || 0);
  if (!declared) return json({ error: 'length_required' }, 411);
  if (declared > MEDIA.maxVideo) return json({ error: 'too_large' }, 413);
  const bytes = new Uint8Array(await request.arrayBuffer());
  if (bytes.length > MEDIA.maxVideo) return json({ error: 'too_large' }, 413);
  const kind = sniffMedia(bytes);
  if (!kind) return json({ error: 'unsupported_type' }, 415);
  if (kind.kind === 'image' && bytes.length > MEDIA.maxImage) return json({ error: 'too_large' }, 413);
  let name;
  try { name = mediaName(request.headers.get('X-Media-Name')); } catch { name = 'capture'; }
  if (backend === 'release') return uploadMediaRelease(env, bytes, kind, name);
  const id = randomId();
  await env.MEDIA.put(id, bytes, { httpMetadata: { contentType: kind.type }, customMetadata: { kind: kind.kind, name, size: String(bytes.length) } });
  return json({ id, url: `${new URL(request.url).origin}/m/${id}`, kind: kind.kind, name, size: bytes.length }, 201);
}

async function serveMedia(request, env, id) {
  if (!env.MEDIA || !MEDIA_ID.test(id)) return new Response('Not found', { status: 404 });
  const ranged = request.headers.has('range');
  const obj = await env.MEDIA.get(id, ranged ? { range: request.headers } : undefined);
  if (!obj) return new Response('Not found', { status: 404 });
  const h = new Headers({
    'Content-Type': obj.httpMetadata?.contentType || 'application/octet-stream',
    'Content-Disposition': 'inline',
    'X-Content-Type-Options': 'nosniff',
    'Content-Security-Policy': "default-src 'none'; sandbox",
    'Cache-Control': 'public, max-age=31536000, immutable',
    'Accept-Ranges': 'bytes',
    'ETag': obj.httpEtag,
  });
  let status = 200;
  if (ranged && obj.range) {
    const offset = obj.range.offset ?? 0;
    const length = obj.range.length ?? (obj.size - offset);
    h.set('Content-Range', `bytes ${offset}-${offset + length - 1}/${obj.size}`);
    h.set('Content-Length', String(length));
    status = 206;
  } else {
    h.set('Content-Length', String(obj.size));
  }
  return new Response(request.method === 'HEAD' ? null : obj.body, { status, headers: h });
}

async function closeIssue(request, env) {
  let p;
  try { p = await request.json(); } catch { return json({ error: 'invalid_json' }, 400); }
  const number = Number.parseInt(p.number, 10);
  if (!Number.isInteger(number) || number < 1 || !(await verifyManageToken(env, number, p.manage_token))) {
    return json({ error: 'forbidden' }, 403);
  }
  const base = `https://api.github.com/repos/${env.GITHUB_REPO}/issues/${number}`;
  await fetch(`${base}/comments`, {
    method: 'POST', headers: await GH_HEADERS(env),
    body: JSON.stringify({ body: `${AUTHOR_MARK}\n_Demande fermée par son auteur depuis Stellio._` }),
  });
  const res = await fetch(base, {
    method: 'PATCH', headers: await GH_HEADERS(env),
    body: JSON.stringify({ state: 'closed', state_reason: 'not_planned' }),
  });
  if (!res.ok) return json({ error: 'github_error', status: res.status }, 502);
  return json({ ok: true });
}

async function commentIssue(request, env) {
  let p;
  try { p = await request.json(); } catch { return json({ error: 'invalid_json' }, 400); }
  const number = Number.parseInt(p.number, 10);
  if (!Number.isInteger(number) || number < 1 || !(await verifyManageToken(env, number, p.manage_token))) {
    return json({ error: 'forbidden' }, 403);
  }
  const text = clean(p.body, COMMENT.max);
  if (text.length < 1) return json({ error: 'comment_too_short' }, 400);
  const res = await fetch(`https://api.github.com/repos/${env.GITHUB_REPO}/issues/${number}/comments`, {
    method: 'POST', headers: await GH_HEADERS(env),
    body: JSON.stringify({ body: `${AUTHOR_MARK}\n**Réponse de l'auteur de la demande** (envoyée depuis Stellio) :\n\n${defang(text)}` }),
  });
  if (res.status !== 201) { console.log('GitHub comment error', res.status, await res.text()); return json({ error: 'github_error', status: res.status }, 502); }
  const c = await res.json();
  return json({ ok: true, id: c.id, created_at: c.created_at }, 201);
}

const hexBytes = (h) => Uint8Array.from(h.match(/../g), (x) => parseInt(x, 16));
async function webhookValid(env, raw, header) {
  if (!env.WEBHOOK_SECRET || !/^sha256=[0-9a-f]{64}$/.test(String(header || ''))) return false;
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(env.WEBHOOK_SECRET), { name: 'HMAC', hash: 'SHA-256' }, false, ['verify']);
  return crypto.subtle.verify('HMAC', key, hexBytes(header.slice(7)), new TextEncoder().encode(raw));
}
async function gh(env, url, opts = {}) {
  let r = await fetch(url, { ...opts, headers: await GH_HEADERS(env) });
  if (r.status === 403 && hasApp(env)) { appCache.token = null; r = await fetch(url, { ...opts, headers: await GH_HEADERS(env) }); }
  return r;
}
function mediaLinks(env, body) {
  const repo = mediaRepo(env).replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const re = new RegExp(`https://github\\.com/${repo}/releases/download/(stellio-media-\\d{4}-\\d{2})/([0-9a-f]{32}\\.(?:png|jpg|gif|webp|mp4|mov|webm))`, 'gi');
  const byTag = new Map();
  for (const m of String(body || '').matchAll(re)) { const t = m[1], n = m[2].toLowerCase(); if (!byTag.has(t)) byTag.set(t, new Set()); byTag.get(t).add(n); }
  return byTag;
}
async function cleanMedia(env, body) {
  const out = { deleted: 0, releases_removed: 0, errors: 0 };
  const api = `https://api.github.com/repos/${mediaRepo(env)}`;
  const d = new Date(), current = `stellio-media-${d.getUTCFullYear()}-${String(d.getUTCMonth() + 1).padStart(2, '0')}`;
  for (const [tag, names] of mediaLinks(env, body)) {
    const rr = await gh(env, `${api}/releases/tags/${tag}`);
    if (rr.status === 404) continue;
    if (rr.status !== 200) { out.errors++; console.log('cleanup lookup', rr.status); continue; }
    const rel = await rr.json();
    const lr = await gh(env, `${api}/releases/${rel.id}/assets?per_page=100`);
    if (lr.status !== 200) { out.errors++; console.log('cleanup list', lr.status); continue; }
    let left = await lr.json();
    for (const a of left) {
      if (!names.has(String(a.name || '').toLowerCase()) || !ASSET_NAME.test(a.name)) continue;
      const dr = await gh(env, `${api}/releases/assets/${a.id}`, { method: 'DELETE' });
      if (dr.status === 204) { out.deleted++; left = left.filter((x) => x.id !== a.id); } else { out.errors++; console.log('cleanup delete', dr.status); }
    }
    if (!left.length && tag !== current) {
      const xr = await gh(env, `${api}/releases/${rel.id}`, { method: 'DELETE' });
      if (xr.status === 204) { out.releases_removed++; await gh(env, `${api}/git/refs/tags/${tag}`, { method: 'DELETE' }); } else { out.errors++; console.log('cleanup release', xr.status); }
    }
  }
  return out;
}
async function githubWebhook(request, env) {
  if (!env.WEBHOOK_SECRET || !hasAuth(env) || !env.GITHUB_REPO) return json({ error: 'webhook_not_configured' }, 503);
  if (Number(request.headers.get('content-length') || 0) > 2000000) return json({ error: 'too_large' }, 413);
  const raw = await request.text();
  if (!(await webhookValid(env, raw, request.headers.get('X-Hub-Signature-256')))) return json({ error: 'bad_signature' }, 401);
  const event = request.headers.get('X-GitHub-Event');
  if (event === 'ping') return json({ ok: true, pong: true });
  let p; try { p = JSON.parse(raw); } catch { return json({ error: 'bad_json' }, 400); }
  const sameRepo = String(p.repository && p.repository.full_name || '').toLowerCase() === String(env.GITHUB_REPO).toLowerCase();
  const wanted = p.action === 'deleted' || (p.action === 'closed' && env.MEDIA_CLEAN_ON_CLOSE === '1');
  const ours = p.issue && typeof p.issue.body === 'string' && p.issue.body.includes('_Envoyé depuis Stellio_');
  if (event !== 'issues' || !sameRepo || !wanted || !ours) return json({ ok: true, ignored: true });
  return json({ ok: true, ...(await cleanMedia(env, p.issue.body)) });
}

export default {
  async fetch(request, env) {
    try { return await handle(request, env); } catch (e) { console.log('relay error', String(e && e.message || e)); return json({ error: 'github_error', step: 'relay', why: String(e && e.message || e).slice(0, 140) }, 502); }
  },
};

async function handle(request, env) {
  {
    const path = new URL(request.url).pathname.replace(/\/+$/, '');

    if ((request.method === 'GET' || request.method === 'HEAD') && path.startsWith('/m/')) return serveMedia(request, env, path.slice(3));
    if (request.method === 'GET' && path === '') {
      return json({ ok: true, media: !!mediaBackend(env), storage: mediaBackend(env), max_image: MEDIA.maxImage, max_video: MEDIA.maxVideo, max_files: MEDIA.maxFiles, comment: true, max_comment: COMMENT.max, code: true, max_code_total: CODE.maxTotal, max_code_blocks: CODE.maxBlocks });
    }

    if (request.method !== 'POST') return json({ error: 'method_not_allowed' }, 405);
    if (path === '/webhook') return githubWebhook(request, env);
    if (!hasAuth(env) || !manageSecret(env) || !env.GITHUB_REPO) return json({ error: 'relay_not_configured' }, 500);

    if (env.RATE_LIMITER) {
      const key = request.headers.get('CF-Connecting-IP') || 'unknown';
      const { success } = await env.RATE_LIMITER.limit({ key });
      if (!success) return json({ error: 'rate_limited' }, 429);
    }
    if (path === '/media') return uploadMedia(request, env);
    if (Number(request.headers.get('content-length') || 0) > 70000) return json({ error: 'too_large' }, 413);

    if (path === '/issue') return createIssue(request, env);
    if (path === '/issue/close') return closeIssue(request, env);
    if (path === '/issue/comment') return commentIssue(request, env);
    return json({ error: 'not_found' }, 404);
  }
}
