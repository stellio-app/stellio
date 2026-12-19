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
    _d, idx = cKDTree(pts).query(centroids)
    return rgb[idx]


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
