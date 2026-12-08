# Mustang Events container image, configured entirely by environment variables
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py db.py config.py healthcheck.py ./

RUN useradd --create-home appuser && mkdir /data && chown appuser /data
USER appuser

# Safe defaults. Anything secret (SECRET_KEY) is never baked into the image.
ENV APP_ENV=production \
    PORT=8000 \
    DATABASE_PATH=/data/events.db \
    LOG_LEVEL=INFO

EXPOSE 8000

HEALTHCHECK --interval=5s --timeout=3s --retries=3 CMD ["python", "healthcheck.py"]

# Gunicorn listens on 0.0.0.0:$PORT when the PORT variable is set.
CMD ["gunicorn", "--access-logfile", "-", "app:create_app()"]
