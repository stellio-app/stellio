"""Couleurs d'un 3MF peint : transfert vers les pièces découpées et écriture des triangles peints."""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np


def sidecar(model_path: str | Path) -> Path:
    return Path(str(model_path) + ".rgb.npz")


def load_source(model_path: str | Path):
    """(centres de faces relatifs au coin min du modèle, couleurs RVB) ou None."""
    p = sidecar(model_path)
    if not p.is_file():
        return None
    try:
        with np.load(p) as z:
            return np.asarray(z["cen"], dtype=float), np.asarray(z["rgb"], dtype=np.uint8)
    except Exception:
        return None


def _rot(angles) -> np.ndarray:
    ax, ay, az = (math.radians(float(a)) for a in angles)
    cx, sx, cy, sy, cz, sz = math.cos(ax), math.sin(ax), math.cos(ay), math.sin(ay), math.cos(az), math.sin(az)
    rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return rz @ ry @ rx


def up_rotation(up: str) -> np.ndarray:
    return {"z": _rot((0, 0, 0)), "y": _rot((90, 0, 0)), "-y": _rot((-90, 0, 0)),
            "x": _rot((0, -90, 0)), "-z": _rot((180, 0, 0))}[up.lower()]


def to_model_frame(src, base_min, up: str, bbox_lo, bbox_hi, factor: float):
    """Centres de faces dans le repère du modèle mis à l'échelle (posé sur z=0, centré en XY).
    bbox_lo / bbox_hi : boîte du modèle après rotation « haut » et avant mise à l'échelle."""
    cen, rgb = src
    pts = (cen + np.asarray(base_min, dtype=float)) @ up_rotation(up).T * float(factor)
    lo = np.asarray(bbox_lo, dtype=float) * float(factor)
    hi = np.asarray(bbox_hi, dtype=float) * float(factor)
    shift = np.array([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
    return pts + shift, rgb


def piece_colors(src, final_vertices, placement, printable_vertices, printable_faces):
    """Couleur RVB de chaque face de la pièce posée sur le plateau (face source la plus proche)."""
    from scipy.spatial import cKDTree

    cen, rgb = src
    rot = _rot(placement.rotation)
    if placement.spin:
        rot = _rot((0, 0, placement.spin)) @ rot
    fv = np.asarray(final_vertices, dtype=float) @ rot.T
    lo, hi = fv.min(axis=0), fv.max(axis=0)
    shift = np.array([-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2]])
    pts = cen @ rot.T + shift
    pv = np.asarray(printable_vertices, dtype=float)
    centroids = pv[np.asarray(printable_faces, dtype=np.int64)].mean(axis=1)
    faces = np.asarray(printable_faces, dtype=np.int64)
    tree = cKDTree(pts)
    k = int(min(32, len(pts)))
    if k == 1:
        return rgb[tree.query(centroids)[1].reshape(-1)]
    sample = pts[:: max(1, len(pts) // 20000)]
    sp = float(np.median(tree.query(sample, k=2)[0][:, 1])) if len(sample) > 1 else 1.0
    sigma = max(2.0 * sp, 1.5)
    dist, idx = tree.query(centroids, k=k)
    pal, inv = np.unique(rgb, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    n = len(centroids)
    w = np.exp(-0.5 * (dist / sigma) ** 2) + 1e-9
    w[:, 0] += 1e-6
    votes = np.zeros((n, len(pal)))
    rows = np.arange(n)
    for j in range(k):
        np.add.at(votes, (rows, inv[idx[:, j]]), w[:, j])
    lab = votes.argmax(axis=1)
    lab = _smooth_labels(lab, faces, len(pal), 6)
    return pal[lab]


def _smooth_labels(lab, faces, ncol, passes: int = 3):
    """Retire les triangles isolés : une face prend la couleur de ses voisines quand au moins deux sur trois sont d'accord contre elle."""
    nf = len(faces)
    if nf == 0 or ncol < 2:
        return lab
    e = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]], axis=0)
    fid = np.tile(np.arange(nf), 3)
    key = np.sort(e, axis=1)
    order = np.lexsort((key[:, 1], key[:, 0]))
    ks, fs = key[order], fid[order]
    same = (ks[1:] == ks[:-1]).all(axis=1)
    a, b = fs[:-1][same], fs[1:][same]
    pairs = np.concatenate([np.stack([a, b], 1), np.stack([b, a], 1)], axis=0)
    lab = lab.copy()
    for _ in range(passes):
        cnt = np.zeros((nf, ncol), dtype=np.int32)
        np.add.at(cnt, (pairs[:, 0], lab[pairs[:, 1]]), 1)
        best = cnt.argmax(axis=1)
        own = cnt[np.arange(nf), lab]
        top = cnt[np.arange(nf), best]
        change = (best != lab) & (top >= 2) & (own <= 1)
        if not change.any():
            break
        lab[change] = best[change]
    return lab


def palette(colors_per_object, max_colors: int = 16):
    cols, counts = [], []
    for fr in colors_per_object:
        if fr is None:
            continue
        u, c = np.unique(np.asarray(fr, dtype=np.int64), axis=0, return_counts=True)
        cols.append(u)
        counts.append(c)
    if not cols:
        return None
    allc = np.vstack(cols)
    allw = np.concatenate(counts)
    u, inv = np.unique(allc, axis=0, return_inverse=True)
    w = np.bincount(inv.reshape(-1), weights=allw)
    order = np.argsort(-w)
    return [tuple(int(x) for x in c) for c in u[order[:max_colors]]]


def states(frgb, pal) -> np.ndarray:
    p = np.asarray(pal, dtype=np.int64)
    fr = np.asarray(frgb, dtype=np.int64)
    d = ((fr[:, None, :] - p[None, :, :]) ** 2).sum(axis=2)
    return d.argmin(axis=1) + 1


def paint_code(state: int) -> str:
    if state < 3:
        return "%X" % (state << 2)
    return "%XC" % (state - 3)


def _face_neighbors(faces):
    nf = len(faces)
    e = np.concatenate([faces[:, [0, 1]], faces[:, [1, 2]], faces[:, [2, 0]]], axis=0)
    fid = np.tile(np.arange(nf), 3)
    key = np.sort(e, axis=1)
    order = np.lexsort((key[:, 1], key[:, 0]))
    ks, fs = key[order], fid[order]
    same = (ks[1:] == ks[:-1]).all(axis=1)
    a, b = fs[:-1][same], fs[1:][same]
    return np.concatenate([a, b]), np.concatenate([b, a])


def _split_edges(vertices, faces, flag_faces, max_edge):
    """Coupe au milieu les arêtes longues des faces choisies ; le maillage reste conforme (aucune fissure)."""
    v = np.asarray(vertices, dtype=float)
    f = np.asarray(faces, dtype=np.int64)
    ev = np.stack([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]], axis=1)
    key = np.sort(ev.reshape(-1, 2), axis=1)
    ln = np.linalg.norm(v[key[:, 0]] - v[key[:, 1]], axis=1)
    want = (ln > max_edge) & np.repeat(flag_faces, 3)
    uk, inv = np.unique(key, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    split = np.zeros(len(uk), dtype=bool)
    split[inv[want]] = True
    if not split.any():
        return v, f, False
    mid = np.full(len(uk), -1, dtype=np.int64)
    sel = np.nonzero(split)[0]
    mid[sel] = len(v) + np.arange(len(sel))
    nv = np.vstack([v, (v[uk[sel, 0]] + v[uk[sel, 1]]) / 2])
    m = mid[inv].reshape(-1, 3)
    cnt = (m >= 0).sum(axis=1)
    out = [f[cnt == 0]]
    for n in (1, 2, 3):
        idx = np.nonzero(cnt == n)[0]
        if not len(idx):
            continue
        ff, mm = f[idx], m[idx]
        if n == 1:
            r = np.argmax(mm >= 0, axis=1)
        elif n == 2:
            r = np.argmax(mm < 0, axis=1)
            r = (r + 1) % 3
        else:
            r = np.zeros(len(idx), dtype=np.int64)
        ar = np.arange(len(idx))
        v0, v1, v2 = ff[ar, r], ff[ar, (r + 1) % 3], ff[ar, (r + 2) % 3]
        m0, m1, m2 = mm[ar, r], mm[ar, (r + 1) % 3], mm[ar, (r + 2) % 3]
        if n == 1:
            out += [np.stack([v0, m0, v2], 1), np.stack([m0, v1, v2], 1)]
        elif n == 2:
            out += [np.stack([m0, v1, m1], 1), np.stack([v0, m0, m1], 1), np.stack([v0, m1, v2], 1)]
        else:
            out += [np.stack([v0, m0, m2], 1), np.stack([m0, v1, m1], 1), np.stack([m2, m1, v2], 1), np.stack([m0, m1, m2], 1)]
    return nv, np.vstack(out), True


def refined_piece_colors(src, final_vertices, placement, vertices, faces, max_edge=0.8, rounds=5, cap=900000):
    """Couleurs d'une pièce ; les triangles situés à la frontière entre deux couleurs sont découpés plus finement
    pour que la limite soit lisse au lieu de suivre les grands triangles du modèle d'origine."""
    v = np.asarray(vertices, dtype=float)
    f = np.asarray(faces, dtype=np.int64)
    rgb = piece_colors(src, final_vertices, placement, v, f)
    for _ in range(rounds):
        if len(f) > cap:
            break
        pal, inv = np.unique(rgb, axis=0, return_inverse=True)
        if len(pal) < 2:
            break
        inv = inv.reshape(-1)
        a, b = _face_neighbors(f)
        edge = np.zeros(len(f), dtype=bool)
        diff = inv[a] != inv[b]
        edge[a[diff]] = True
        if not edge.any():
            break
        v, f, changed = _split_edges(v, f, edge, max_edge)
        if not changed:
            break
        rgb = piece_colors(src, final_vertices, placement, v, f)
    return v, f, rgb
