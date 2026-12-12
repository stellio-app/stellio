import io
import os
import tempfile

import conftest
import test_v132_download_choose as T


class _Body:
    def __init__(self, data):
        self.b = io.BytesIO(data)
        self.headers = {'Content-Length': str(len(data))}

    def read(self, n=-1):
        return self.b.read(n)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def test_makerworld_download_is_recorded_and_history_not_cached(monkeypatch):
    ns, c, calls = T._boot(monkeypatch)
    import urllib.request
    monkeypatch.setattr(urllib.request, 'urlopen', lambda req, timeout=0: _Body(b'PK\x03\x04dummy3mf'))
    r = c.post('/api/download', json={'url': 'https://makerworld.com/en/models/123#profileId-2', 'download_id': 5, 'custom_path': tempfile.mkdtemp()})
    assert r.status_code == 200
    try:
        os.remove(r.get_json()['path'])
    except OSError:
        pass
    h = c.get('/api/download-history')
    assert h.headers['Cache-Control'] == 'no-store'
    rows = h.get_json()
    assert len(rows) == 1 and rows[0]['platform'] == 'MakerWorld' and rows[0]['file_name'].endswith('.3mf')


def test_history_ui_fetch_no_store_and_list_before_updates_card():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    js = open(os.path.join(root, 'interface', 'script.js'), encoding='utf-8').read()
    html = open(os.path.join(root, 'interface', 'index.html'), encoding='utf-8').read()
    assert "api/download-history`, { cache: 'no-store' }" in js
    assert "'page-history')?.classList.contains('active')) loadDownloadHistory()" in js
    assert html.index('id="download-history-select"') < html.index('id="model-updates-card"')
