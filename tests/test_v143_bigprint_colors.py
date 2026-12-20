import os
import sys

import numpy as np
import trimesh

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bundled_plugins', 'bigprint'))
from bigprint import colors as C  # noqa: E402


class _Placement:
    rotation = (0, 0, 0)
    spin = 0


def test_split_edges_keeps_the_mesh_watertight_and_the_volume():
    m = trimesh.creation.icosphere(subdivisions=3, radius=50)
    flag = np.random.default_rng(0).random(len(m.faces)) < 0.3
    v, f, changed = C._split_edges(m.vertices, m.faces, flag, 0.0)
    t = trimesh.Trimesh(v, f, process=False)
    assert changed and len(f) > len(m.faces)
    assert t.is_watertight and t.is_winding_consistent and abs(t.volume - m.volume) < 1e-6


def test_refined_colors_follow_the_colour_boundary_with_more_triangles_only_there():
    m = trimesh.creation.icosphere(subdivisions=3, radius=50)
    cen = m.triangles_center
    rgb = np.where((cen[:, 2] > 20)[:, None], [0, 0, 255], [255, 255, 0]).astype(np.uint8)
    pv = m.vertices + np.array([0, 0, 50])
    v, f, c = C.refined_piece_colors((cen, rgb), m.vertices, _Placement, pv, m.faces, max_edge=2.0)
    assert len(f) > len(m.faces) and len(c) == len(f)
    assert trimesh.Trimesh(v, f, process=False).is_watertight
    assert len(f) < len(m.faces) * 4


def test_isolated_triangles_take_the_colour_of_their_neighbours():
    m = trimesh.creation.icosphere(subdivisions=2, radius=10)
    lab = np.zeros(len(m.faces), dtype=np.int64)
    lab[5] = 1
    out = C._smooth_labels(lab, np.asarray(m.faces), 2)
    assert out[5] == 0
