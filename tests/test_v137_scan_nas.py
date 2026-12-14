import os
import tempfile

import pytest


@pytest.fixture(scope='module')
def srv():
    os.environ.update(STELLIO_NO_AUTO_INSTALL='1')
    from conftest import boot_main
    return boot_main(data_dir=tempfile.mkdtemp(), skip_on_error=False)


def _w(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'wb') as f:
        f.write(b'solid x\nendsolid x\n')


def test_scan_skips_mac_resource_files_and_nas_system_folders(srv):
    d = tempfile.mkdtemp()
    _w(os.path.join(d, 'ok.stl'))
    _w(os.path.join(d, 'sub', 'ok2.stl'))
    _w(os.path.join(d, '._ok.stl'))
    _w(os.path.join(d, '.hidden', 'a.stl'))
    _w(os.path.join(d, '@eaDir', 'ok.stl', 'b.stl'))
    _w(os.path.join(d, '#recycle', 'c.stl'))
    _w(os.path.join(d, '#snapshot', 'd.stl'))
    _w(os.path.join(d, '#Mes favoris', 'e.stl'))
    names = sorted(os.path.relpath(f['path'], d).replace('\\', '/') for f in srv['scan_local_folder'](d))
    assert names == ['#Mes favoris/e.stl', 'ok.stl', 'sub/ok2.stl']
