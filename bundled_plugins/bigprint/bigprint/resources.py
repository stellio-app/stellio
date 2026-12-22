"""Mémoire disponible et estimation indicative avant un calcul lourd."""

from __future__ import annotations

import os
import sys

BASE_MB = 300.0
MB_PER_TRIANGLE = 0.003
SMOOTH_FACTOR = 1.5
WARN_RATIO = 0.6
DEFAULT_LIMIT_MTRI = 1.5


def available_mb() -> float | None:
    try:
        import psutil

        return psutil.virtual_memory().available / 1048576
    except Exception:
        pass
    if sys.platform.startswith("win"):
        try:
            import ctypes

            class _Status(ctypes.Structure):
                _fields_ = [
                    ("dwLength", ctypes.c_ulong),
                    ("dwMemoryLoad", ctypes.c_ulong),
                    ("ullTotalPhys", ctypes.c_ulonglong),
                    ("ullAvailPhys", ctypes.c_ulonglong),
                    ("ullTotalPageFile", ctypes.c_ulonglong),
                    ("ullAvailPageFile", ctypes.c_ulonglong),
                    ("ullTotalVirtual", ctypes.c_ulonglong),
                    ("ullAvailVirtual", ctypes.c_ulonglong),
                    ("sullAvailExtendedVirtual", ctypes.c_ulonglong),
                ]

            st = _Status()
            st.dwLength = ctypes.sizeof(_Status)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st)):
                return st.ullAvailPhys / 1048576
        except Exception:
            return None
        return None
    try:
        with open("/proc/meminfo", "r", encoding="ascii") as f:
            for line in f:
                if line.startswith("MemAvailable:"):
                    return int(line.split()[1]) / 1024
    except (OSError, ValueError, IndexError):
        pass
    try:
        return os.sysconf("SC_AVPHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") / 1048576
    except (ValueError, OSError, AttributeError):
        return None


def estimate_mb(triangles: int, smooth: bool = False) -> float:
    return BASE_MB + max(0, int(triangles)) * MB_PER_TRIANGLE * (SMOOTH_FACTOR if smooth else 1.0)


def precheck(triangles: int, smooth: bool = False, limit_mtri: float | None = None, free_mb: float | None = None) -> dict:
    """Niveau « ok », « warn » ou « danger » ; l'estimation est indicative (mesures sur des sphères, un seul morceau)."""
    limit = DEFAULT_LIMIT_MTRI if limit_mtri is None else max(0.05, min(50.0, float(limit_mtri)))
    free = available_mb() if free_mb is None else free_mb
    need = estimate_mb(triangles, smooth)
    reasons = []
    level = "ok"
    if triangles > limit * 1e6:
        level = "danger"
        reasons.append("triangles_limit")
    if free is not None:
        if need > free:
            level = "danger"
            reasons.append("memory_short")
        elif need > free * WARN_RATIO and level == "ok":
            level = "warn"
            reasons.append("memory_tight")
    return {
        "level": level,
        "reasons": reasons,
        "triangles": int(triangles),
        "limit_mtri": limit,
        "need_mb": round(need),
        "free_mb": None if free is None else round(free),
    }
