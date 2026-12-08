"""Empreintes non cryptographiques (clés de cache, identifiants de fichiers).

MD5/SHA1 ne servent ici qu'à fabriquer des noms/clés stables, jamais à
protéger un secret. On le déclare explicitement (usedforsecurity=False,
Python 3.9+) tout en restant compatible Python 3.8.
"""
import hashlib


def md5(data=b""):
    try:
        return hashlib.md5(data, usedforsecurity=False)
    except TypeError:  # Python 3.8
        return hashlib.md5(data)  # nosec B324


def sha1(data=b""):
    try:
        return hashlib.sha1(data, usedforsecurity=False)
    except TypeError:  # Python 3.8
        return hashlib.sha1(data)  # nosec B324
