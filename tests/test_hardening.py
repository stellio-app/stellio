"""Durcissement issu de l'audit : MD5/SHA1 non sécuritaires déclarés, XML sans DTD."""
import hashlib, io, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_hashing_shim_matches_hashlib():
    from modules import _hashing
    assert _hashing.md5(b"abc").hexdigest() == hashlib.md5(b"abc").hexdigest()
    assert _hashing.sha1(b"abc").hexdigest() == hashlib.sha1(b"abc").hexdigest()


def test_no_direct_md5_sha1_calls():
    bad = []
    for p in list(ROOT.glob("*.py")) + list((ROOT / "modules").glob("*.py")) + list((ROOT / "bundled_plugins").rglob("*.py")):
        if p.name in ("_hashing.py", "file_convert.py"):  # helpers avec repli Python 3.8
            continue
        if re.search(r"hashlib\.(md5|sha1)\(", p.read_text(encoding="utf-8", errors="replace")):
            bad.append(str(p.relative_to(ROOT)))
    assert not bad, bad


def test_extractall_calls_are_annotated():
    src = (ROOT / "main.py").read_text(encoding="utf-8")
    for line in src.splitlines():
        if ".extractall(" in line:
            assert "nosec B202" in line, line


def test_publish_scripts_present():
    sh = (ROOT / "publier.sh").read_text(encoding="utf-8")
    bat = (ROOT / "publier.bat").read_text(encoding="utf-8")
    for txt in (sh, bat):
        assert "checkout origin/main -- apk" in txt
        assert "pull --rebase" in txt and "push origin main" in txt


def test_whats_new_footer_has_no_separator():
    html = (ROOT / "interface" / "index.html").read_text(encoding="utf-8")
    i = html.index('id="modal-whats-new"')
    footer = html[i:i + 2500].split('class="modal-footer"', 1)[1][:60]
    assert "border-top:none" in footer
