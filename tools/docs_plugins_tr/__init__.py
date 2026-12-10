import importlib

LANGS = ['fr', 'en', 'de', 'es', 'it', 'pt', 'ja', 'zh']
UI = {}
CATS = {}
TR = {}
for _l in LANGS:
    _m = importlib.import_module('docs_plugins_tr.' + _l)
    UI[_l] = _m.UI
    CATS[_l] = _m.CATS
    TR[_l] = getattr(_m, 'TR', {})
