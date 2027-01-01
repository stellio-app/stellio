#!/usr/bin/env python3
import os
import sys
import multiprocessing  
from pathlib import Path
import runpy
import logging
from logging.handlers import RotatingFileHandler

def _app_dir() -> Path:
    """
    Localise le dossier "app/" contenant main.py + les ressources.
    - Windows/Linux (--onedir) : il est copie a cote de l'executable -> dist/Stellio/app
    - macOS (--windowed, empaquete en .app) : l'executable vit dans Stellio.app/Contents/MacOS/,
      le dossier "app" est copie dans Stellio.app/Contents/Resources/app pour respecter la
      convention Apple (donnees dans Resources, binaires dans MacOS).
    - Mode source (non fige) : a cote de ce fichier.
    """
    if getattr(sys, "frozen", False):
        exe_path = Path(sys.executable).resolve()
        if sys.platform == "darwin" and "MacOS" in exe_path.parent.name:
            contents_dir = exe_path.parent.parent
            resources_app = contents_dir / "Resources" / "app"
            if resources_app.exists():
                return resources_app
        base = exe_path.parent
    else:
        base = Path(__file__).resolve().parent
    return base / "app"


def _setup_early_env() -> Path:
    app_dir = _app_dir()
    if str(app_dir) not in sys.path:
        sys.path.insert(0, str(app_dir))
    return app_dir

app_dir = _setup_early_env()


def _log_dir_candidates(app_dir: Path):
    """Dossiers de logs possibles, du plus habituel au plus sur.
    Le premier (a cote de l'application) est lu-seul dans un AppImage, dans Program Files
    ou dans un bac a sable : on bascule alors sur le dossier de donnees de l'utilisateur."""
    yield app_dir.parent / "logs"
    env_dir = os.environ.get("STELLIO_DATA_DIR", "").strip()
    if env_dir:
        yield Path(env_dir) / "logs"
    if os.name == "nt":
        yield Path(os.environ.get("APPDATA", str(Path.home() / "AppData" / "Roaming"))) / "Stellio" / "logs"
    else:
        yield Path.home() / ".stellio" / "logs"
    import tempfile
    yield Path(tempfile.gettempdir()) / "stellio-logs"


def _setup_bootstrap_logger(app_dir: Path) -> logging.Logger:
    logger = logging.getLogger("stellio.launcher")
    logger.setLevel(logging.INFO)
    for log_dir in _log_dir_candidates(app_dir):
        try:
            log_dir.mkdir(parents=True, exist_ok=True)
            handler = RotatingFileHandler(
                log_dir / "launcher.log", maxBytes=2_000_000, backupCount=2, encoding="utf-8"
            )
        except OSError:
            continue
        handler.setFormatter(logging.Formatter("[%(asctime)s] %(levelname)-8s %(message)s"))
        logger.addHandler(handler)
        return logger
    logger.addHandler(logging.NullHandler())
    return logger


def _show_fatal_error(message: str) -> None:
    try:
        if sys.platform == "win32":
            import ctypes
            ctypes.windll.user32.MessageBoxW(0, message, "Stellio — Erreur au demarrage", 0x10)
            return
        import tkinter as tk
        from tkinter import messagebox
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Stellio — Erreur au demarrage", message)
        root.destroy()
    except Exception:
        print(message, file=sys.stderr)


_PRELOAD_MODULES = [
    "sqlite3", "ssl", "hashlib", "tkinter", "tkinter.ttk", "webbrowser",
    "difflib", "multiprocessing", "concurrent.futures", "secrets", "shlex",
    "calendar",
    "flask", "werkzeug", "waitress", "webview", "imageio", "trimesh",
    "pyrender", "OpenGL", "OpenGL.GL", "numpy", "PIL", "PIL.Image",
    "matplotlib", "mpl_toolkits.mplot3d", "mpl_toolkits.mplot3d.art3d",
    "fast_simplification", "pymeshfix", "shapely", "rectpack",
    "smbclient", "smbprotocol", "paho.mqtt.client", "serial.tools.list_ports", "requests",
    "cryptography", "cryptography.hazmat.primitives.ciphers", "rarfile",
    "py7zr", "defusedxml", "defusedxml.ElementTree", "nest_asyncio",
    "psutil", "packaging", "packaging.version", "qrcode", "websocket",
    "flashforge", "reportlab", "reportlab.platypus",
    "plyer", "openpyxl", "xlrd",
]


def _try_import(module_name: str):
    try:
        __import__(module_name)
        return module_name, None
    except Exception as e:
        return module_name, e


def _preload_dependencies(log) -> None:
    if os.environ.get("STELLIO_DIAG_PRELOAD", "").strip().lower() not in ("1", "true", "yes"):
        log("[PRELOAD] Verification des dependances ignoree (demarrage plus rapide). "
            "Definir STELLIO_DIAG_PRELOAD=1 pour la reactiver en cas de probleme d'installation.")
        return

    modules = list(_PRELOAD_MODULES)
    if os.environ.get("STELLIO_TELEGRAM_VARIANT", "").strip().lower() in ("1", "true", "yes"):
        modules.append("telethon")

    import concurrent.futures
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        for module_name, err in pool.map(_try_import, modules):
            if err is not None:
                log(f"[PRELOAD] ⚠️ {module_name} indisponible a l'import : {err}")



def _wait_for_previous_instance() -> None:
    raw = os.environ.pop("STELLIO_WAIT_PID", "").strip()
    if not raw.isdigit() or int(raw) == os.getpid():
        return
    pid = int(raw)
    import time
    deadline = time.time() + 40
    try:
        if sys.platform == "win32":
            import ctypes
            handle = ctypes.windll.kernel32.OpenProcess(0x00100000, False, pid)
            if handle:
                ctypes.windll.kernel32.WaitForSingleObject(handle, 40000)
                ctypes.windll.kernel32.CloseHandle(handle)
        else:
            while time.time() < deadline:
                try:
                    os.kill(pid, 0)
                except OSError:
                    break
                time.sleep(0.2)
    except Exception:
        pass
    time.sleep(1.5)


def main() -> int:
    _wait_for_previous_instance()
    app_dir = _app_dir()
    logger = _setup_bootstrap_logger(app_dir)
    log = (lambda *_a, **_k: None) if "--stellio-thumb-worker" in sys.argv else logger.info

    main_py = app_dir / "main.py"
    if not main_py.exists():
        _show_fatal_error(f"main.py introuvable dans {app_dir}.\nInstallation corrompue.")
        return 1

    log("=== Demarrage de Stellio (launcher, sans runtime Python separe) ===")
    log(f"app_dir : {app_dir}")

    launcher_exe = sys.executable if getattr(sys, "frozen", False) else str(Path(__file__).resolve())
    os.environ["STELLIO_LAUNCHER_EXE"] = launcher_exe

    sys.path.insert(0, str(app_dir))
    os.chdir(str(app_dir))

    _preload_dependencies(log)

    log("Lancement de main.py (in-process, meme interpreteur que le launcher)...")
    try:
        runpy.run_path(str(main_py), run_name="stellio_main")
    except SystemExit as e:
        code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
        log(f"main.py a demande une sortie explicite (code {code})")
        return code
    except Exception as e:
        logger.exception("Erreur fatale dans main.py")
        _show_fatal_error(
            "Stellio a rencontre une erreur fatale au demarrage :\n"
            f"{e}\n\nVoir logs\\launcher.log pour le detail complet."
        )
        return 1

    log("main.py termine normalement")
    return 0


if __name__ == "__main__":
    multiprocessing.freeze_support()
    
    sys.exit(main())