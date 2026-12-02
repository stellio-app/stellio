# ============================================================================
# Stellio — image Docker (mode serveur headless)
#   docker build -t stellio .
#   docker run -d -p 5000:5000 -v stellio-data:/data -v /chemin/vers/vos/fichiers:/library stellio
# Ou plus simplement : docker compose up -d   (voir docker-compose.yml)
# ============================================================================
FROM python:3.12-slim-bookworm

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PYOPENGL_PLATFORM=osmesa \
    STELLIO_HEADLESS=1 \
    STELLIO_DATA_DIR=/data \
    STELLIO_PORT=5000 \
    STELLIO_NO_AUTO_INSTALL=1

# Bibliothèques système : rendu 3D hors écran (OSMesa/EGL), images, vidéo (timelapses), archives
RUN apt-get update && apt-get install -y --no-install-recommends \
        build-essential git curl ffmpeg \
        libjpeg-dev zlib1g-dev libpng-dev libopenblas-dev \
        libgl1 libosmesa6 libegl1 libglib2.0-0 \
        p7zip-full unrar-free \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Dépendances Python d'abord (couche mise en cache tant que requirements.txt ne change pas).
# pyinstaller ne sert qu'à fabriquer les exécutables de bureau : inutile dans une image serveur.
COPY requirements.txt .
RUN grep -v -i '^pyinstaller' requirements.txt > requirements-docker.txt \
    && pip install -r requirements-docker.txt

COPY . .

# Bytecode des modules précompilé à la construction (gain mesuré : ≈ 0,3 s au premier démarrage d'un conteneur neuf ; main.py, lancé comme script, n'est jamais mis en cache par Python).
RUN python -m compileall -q -j 0 main.py modules tools || true

# Utilisateur non privilégié ; /data = base, vignettes, réglages ; /library = vos fichiers 3D
RUN useradd --create-home --uid 1000 stellio \
    && mkdir -p /data /library \
    && chown -R stellio:stellio /app /data /library
USER stellio

VOLUME ["/data"]
EXPOSE 5000

HEALTHCHECK --interval=30s --timeout=5s --start-period=60s --retries=3 \
    CMD python -c "import os,urllib.request as u; u.urlopen('http://127.0.0.1:%s/api/ping' % os.environ.get('STELLIO_PORT','5000'), timeout=4)" || exit 1

CMD ["python", "main.py"]
