import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _read(rel):
    with open(os.path.join(ROOT, rel), encoding='utf-8') as f:
        return f.read()


def test_update_guard_is_copied_by_every_build_job():
    wf = _read('.github/workflows/build-and-sign.yml')
    assert wf.count('update_guard.py') >= 7
    for marker in ('Copy-Item "update_guard.py"', 'cp update_guard.py "$APP_DIR/update_guard.py"'):
        assert marker in wf
    assert len(re.findall(r'cp update_guard\.py "\$APP_DIR/update_guard\.py"', wf)) == 2


def test_in_app_updater_recognises_update_guard():
    assert "'update_guard.py'}" in _read('main.py')


def test_startup_survives_missing_update_guard(tmp_path):
    import shutil
    import subprocess
    import sys
    src = tmp_path / 'app'
    src.mkdir()
    code = _read('main.py')
    start = code.index('try:\n    import update_guard as _update_guard')
    end = code.index('def _update_guard_restart')
    snippet = code[start:end]
    probe = (
        "import os, logging\napp_logger = logging.getLogger('x')\n" + snippet +
        "\nassert _update_guard.boot_check('d', '1', 'l') == 'none'\n"
        "assert _update_guard.read_failure('d') == {}\n"
        "try:\n    _update_guard.snapshot('a', 'b', 'c', '1', '2', None)\n    raise SystemExit('no error')\nexcept RuntimeError:\n    pass\nprint('OK')\n"
    )
    (src / 'probe.py').write_text(probe, encoding='utf-8')
    out = subprocess.run([sys.executable, '-I', str(src / 'probe.py')], capture_output=True, text=True, cwd=str(src))
    assert out.stdout.strip().endswith('OK'), out.stderr
    shutil.rmtree(src)
