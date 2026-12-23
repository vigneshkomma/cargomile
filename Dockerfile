FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000 \
    DJANGO_SETTINGS_MODULE=cargomile.settings.production \
    DJANGO_DEBUG=0 \
    DJANGO_SECRET_KEY=change-me-for-a-real-deployment \
    DJANGO_ALLOWED_HOSTS="*" \
    DJANGO_DB_PATH=/app/data/db.sqlite3 \
    DJANGO_MEDIA_ROOT=/app/media \
    WAGTAILADMIN_BASE_URL=http://localhost:8000 \
    SEED_DEMO=auto

WORKDIR /app

RUN groupadd --system app && useradd --system --gid app --create-home app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
RUN mkdir -p /app/data /app/media /app/static \
    && chmod +x /app/docker-entrypoint.sh \
    && chown -R app:app /app

USER app

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=25s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/healthz/', timeout=4)" || exit 1

ENTRYPOINT ["/app/docker-entrypoint.sh"]
