"""
ASGI entrypoint for the Notes Backend FastAPI application.

This module exposes the FastAPI application instance as `app` for ASGI servers
(e.g., uvicorn, gunicorn with uvicorn workers) used by the preview environment.

Usage:
- The hosting environment should import `main:app` and run it, binding to the
  platform-provided host/port. Do NOT hardcode ports here.

Health:
- GET / -> 200 {"status": "ok"}
"""

from src.api.main import app as app  # re-export for ASGI servers

# PUBLIC_INTERFACE
def get_app():
    """Return the FastAPI application instance for external use (testing/tooling)."""
    return app
