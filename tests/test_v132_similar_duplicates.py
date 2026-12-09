"""1.3.2 : doublons géométriques : la surface départage des formes de même volume et mêmes dimensions, le regroupement n'est plus quadratique, et tous les fichiers sont traités (par tranches) au lieu des seuls 250 plus gros."""
import os
import tempfile
import time

import pytest

import conftest

trimesh = pytest.importorskip('trimesh')


@pytest.fixture(scope='module')
def ns():
    os.environ['STELLIO_NO_AUTO_INSTALL'] = '1'
    os.environ['STELLIO_PLUGIN_NO_BUILTIN_KEY'] = '1'
    return conftest.boot_main(data_dir=tempfile.mkdtemp())


def _sig(vol, dims, surf=None):
    return (vol, sorted(dims), surf) if surf is not None else (vol, sorted(dims))


def test_surface_separates_shapes_with_same_volume_and_dimensions(ns):
    m = ns['_geometric_signatures_match']
    assert m(_sig(1000, [10, 10, 10], 600), _sig(1010, [10, 10, 10.1], 603))
    assert not m(_sig(1000, [10, 10, 10], 600), _sig(1000, [10, 10, 10], 800))
    assert m(_sig(1000, [10, 10, 10]), _sig(1010, [10, 10, 10]))
    assert m(_sig(1000, [10, 10, 10], 0), _sig(1000, [10, 10, 10], 900))
    assert not m(_sig(0, [10, 10, 10], 600), _sig(0, [10, 10, 10], 600))


def test_group_similar_is_orientation_free_and_scales(ns):
    g = ns['_group_similar']
    items = [{'signature': (1000.0 + i * 0.01, [10, 10, 10], 600.0), 'id': i} for i in range(3)] + [{'signature': (5000.0, [10, 20, 25], 1500.0), 'id': 9}]
    groups = g(items)
    assert sorted(len(x['items']) for x in groups) == [1, 3]
    many = [{'signature': (1.0 * (1 + i * 0.2), [i % 50 + 1, 5, 5], 100.0 + i), 'id': i} for i in range(30000)]
    t = time.time()
    ns['_group_similar'](many)
    assert time.time() - t < 10


def _client(ns, folder):
    app = ns['app']
    conn = ns['get_db']()
    conn.execute("INSERT INTO users (username, password_hash, role) VALUES ('admin', 'x', 'admin')")
    uid = conn.execute('SELECT id FROM users ORDER BY id LIMIT 1').fetchone()['id']
    conn.execute("INSERT INTO sources (user_id, name, type, path) VALUES (?, 'dup', 'folder', ?)", (uid, folder))
    conn.commit()
    conn.close()
    c = app.test_client()
    with c.session_transaction() as s:
        s['user_id'], s['role'], s['username'] = uid, 'admin', 'admin'
    return c


def test_endpoint_groups_across_formats_and_processes_in_batches(ns):
    folder = tempfile.mkdtemp()
    cube = trimesh.creation.box(extents=(10, 10, 10))
    cube.export(os.path.join(folder, 'cube_a.stl'))
    cube.copy().apply_transform(trimesh.transformations.rotation_matrix(1.5707963, [0, 0, 1])).export(os.path.join(folder, 'cube_b.obj'))
    trimesh.creation.box(extents=(30, 10, 5)).export(os.path.join(folder, 'long.stl'))
    trimesh.creation.box(extents=(20, 20, 20)).export(os.path.join(folder, 'big.stl'))
    c = _client(ns, folder)
    g = ns['api_find_similar_duplicates'].__globals__
    old = g['SIMILAR_DUPLICATES_MAX_FILES']
    try:
        g['SIMILAR_DUPLICATES_MAX_FILES'] = 1
        first = c.get('/api/files/duplicates/similar').get_json()
        assert first['pending'] == 3 and first['truncated'] is True and first['candidate_count'] == 4
        seen = first
        for _ in range(6):
            if seen['pending'] == 0:
                break
            seen = c.get('/api/files/duplicates/similar').get_json()
        assert seen['pending'] == 0 and seen['truncated'] is False and seen['analyzed_count'] == 4
        assert seen['total_groups'] == 1 and {f['name'] for f in seen['groups'][0]['files']} == {'cube_a.stl', 'cube_b.obj'}
    finally:
        g['SIMILAR_DUPLICATES_MAX_FILES'] = old
    again = c.get('/api/files/duplicates/similar').get_json()
    assert again['pending'] == 0 and again['total_groups'] == 1
