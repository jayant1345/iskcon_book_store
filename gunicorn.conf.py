"""Gunicorn production configuration."""
import os

bind        = f"0.0.0.0:{os.environ.get('PORT', '5000')}"
workers     = int(os.environ.get("GUNICORN_WORKERS", "1"))
threads     = int(os.environ.get("GUNICORN_THREADS", "6"))
max_requests = 1000
max_requests_jitter = 100
timeout     = 120
keepalive   = 5
loglevel    = os.environ.get("LOG_LEVEL", "info")
accesslog   = "-"   # stdout
errorlog    = "-"   # stderr
preload_app = False
