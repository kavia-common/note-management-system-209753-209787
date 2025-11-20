from __future__ import annotations

from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, Query, status

from ..models import Note, NoteCreate, NoteUpdate, PaginatedNotes
from ..services.notes_service import NotesService

router = APIRouter(prefix="/notes", tags=["Notes"])

# Create a module-level singleton service so the in-memory repository persists across requests.
_service_singleton = NotesService()


def get_service() -> NotesService:
    """Dependency provider for NotesService. Returns a process-wide singleton for in-memory persistence."""
    return _service_singleton


@router.post(
    "",
    response_model=Note,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new note",
    description="Create a new note with a title and optional content.",
    responses={
        201: {"description": "Note created successfully"},
        422: {"description": "Validation error"},
    },
)
def create_note(payload: NoteCreate, svc: NotesService = Depends(get_service)) -> Note:
    """Create a new note."""
    return svc.create_note(payload)


@router.get(
    "",
    response_model=PaginatedNotes,
    summary="List notes",
    description="List notes with optional search, pagination using limit and offset. "
                "Results are sorted by most recently updated.",
)
def list_notes(
    q: Optional[str] = Query(None, description="Search query; matches title or content (case-insensitive)."),
    limit: int = Query(20, ge=0, le=1000, description="Max number of items to return."),
    offset: int = Query(0, ge=0, description="Number of items to skip before starting to collect the result."),
    svc: NotesService = Depends(get_service),
) -> PaginatedNotes:
    """List notes; supports search and pagination."""
    return svc.list_notes(q=q, limit=limit, offset=offset)


@router.get(
    "/{note_id}",
    response_model=Note,
    summary="Get a note",
    description="Get a note by its UUID.",
    responses={
        200: {"description": "Note found"},
        404: {"description": "Note not found"},
    },
)
def get_note(note_id: UUID, svc: NotesService = Depends(get_service)) -> Note:
    """Retrieve a single note by ID."""
    return svc.get_note(note_id)


@router.put(
    "/{note_id}",
    response_model=Note,
    summary="Update a note",
    description="Update title and/or content of a note.",
    responses={
        200: {"description": "Note updated"},
        404: {"description": "Note not found"},
        422: {"description": "Validation error"},
    },
)
def update_note(note_id: UUID, payload: NoteUpdate, svc: NotesService = Depends(get_service)) -> Note:
    """Update an existing note by ID."""
    return svc.update_note(note_id, payload)


@router.delete(
    "/{note_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_model=None,  # Explicitly specify no response body for 204
    summary="Delete a note",
    description="Delete a note by its UUID.",
    responses={
        204: {"description": "Note deleted (no content)"},
        404: {"description": "Note not found"},
    },
)
def delete_note(note_id: UUID, svc: NotesService = Depends(get_service)) -> None:
    """Delete a note by ID. Returns 204 if deletion succeeds. No response body returned."""
    svc.delete_note(note_id)
    # Intentionally return no content for 204
