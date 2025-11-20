from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models import HealthResponse
from .routers.notes import router as notes_router

# FastAPI application with metadata and tags
app = FastAPI(
    title="Notes API",
    description=(
        "A simple Notes service providing CRUD operations with search and pagination. "
        "Designed with a repository/service architecture to facilitate future DB integration."
    ),
    version="0.1.0",
    openapi_tags=[
        {"name": "Notes", "description": "Operations for creating, reading, updating, deleting, and listing notes."},
        {"name": "Health", "description": "Service health and readiness probes."},
    ],
)

# CORS - allow localhost origins during development and previews
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost",
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001",
        "*",  # fallback for preview environments
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get(
    "/",
    response_model=HealthResponse,
    tags=["Health"],
    summary="Health Check",
    description="Return service health status.",
)
def health_check() -> HealthResponse:
    """Health probe to indicate the service is up and responsive.

    Returns:
        HealthResponse: Object with a simple status field, typically {"status": "ok"}.
    """
    return HealthResponse(status="ok")


# Include notes router
app.include_router(notes_router)
