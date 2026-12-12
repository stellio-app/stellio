import io
import zipfile


class _NS:
    def __init__(self, g):
        self.__dict__['_g'] = g

    def __getattr__(self, k):
        return self._g[k]


def _big_3mf(objects=12):
    parts = ['<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>\n']
    for oid in range(1, objects + 1):
        parts.append(f'<object id="{oid}" type="model"><mesh><vertices>\n'
                     f'<vertex x="0" y="0" z="0"/>\n<vertex x="{oid}" y="0" z="0"/>\n<vertex x="0" y="{oid}" z="0"/>\n<vertex x="0" y="0" z="{oid}"/>\n'
                     '</vertices><triangles>\n<triangle v1="0" v2="1" v3="2"/>\n<triangle v1="0" v2="1" v3="3"/>\n<triangle v1="0" v2="2" v3="3"/>\n<triangle v1="1" v2="2" v3="3"/>\n'
                     '</triangles></mesh></object>\n')
    parts.append('</resources><build>' + ''.join(f'<item objectid="{i}"/>' for i in range(1, objects + 1)) + '</build></model>')
    xml = ''.join(parts).encode()
    xml += b'<!--' + b'x' * (5 * 1024 * 1024) + b'-->'
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('3D/3dmodel.model', xml)
    return buf.getvalue()


def test_big_3mf_model_is_read_once_for_all_objects(stellio_app, monkeypatch):
    main = _NS(stellio_app.view_functions['api_login'].__globals__)
    data = _big_3mf(12)
    reads = []
    real_read = zipfile.ZipFile.read

    def counting_read(self, name, pwd=None):
        reads.append(name)
        return real_read(self, name, pwd)

    monkeypatch.setattr(zipfile.ZipFile, 'read', counting_read)
    mesh = main._resolve_3mf_plate_mesh(data, [str(i) for i in range(1, 13)])
    assert mesh is not None
    assert len(mesh.vertices) == 12 * 4 and len(mesh.faces) == 12 * 4
    assert reads.count('3D/3dmodel.model') == 1
