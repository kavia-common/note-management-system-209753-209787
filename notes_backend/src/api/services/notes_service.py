from __future__ import annotations

from typing import Optional
from uuid import UUID

from fastapi import HTTPException, status

from ..models import Note, NoteCreate, NoteUpdate, PaginatedNotes
from ..repositories.in_memory import InMemoryNotesRepository


class NotesService:
    """Service layer for Notes. Encapsulates business rules and coordinates with repository."""

    def __init__(self, repo: Optional[InMemoryNotesRepository] = None) -> None:
        self.repo = repo or InMemoryNotesRepository()

    # PUBLIC_INTERFACE
    def create_note(self, payload: NoteCreate) -> Note:
        """Create a new note."""
        return self.repo.create(payload)

    # PUBLIC_INTERFACE
    def get_note(self, note_id: UUID) -> Note:
        """Get a note by id or raise 404."""
        note = self.repo.get(note_id)
        if not note:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
        return note

    # PUBLIC_INTERFACE
    def update_note(self, note_id: UUID, payload: NoteUpdate) -> Note:
        """Update an existing note or raise 404."""
        note = self.repo.update(note_id, payload)
        if not note:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")
        return note

    # PUBLIC_INTERFACE
    def delete_note(self, note_id: UUID) -> None:
        """Delete a note or raise 404."""
        ok = self.repo.delete(note_id)
        if not ok:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Note not found")

    # PUBLIC_INTERFACE
    def list_notes(self, q: Optional[str], limit: int, offset: int) -> PaginatedNotes:
        """List notes with pagination and search."""
        if limit < 0:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="limit must be >= 0")
        if offset < 0:
            raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail="offset must be >= 0")
        items, total = self.repo.list(q=q, limit=limit, offset=offset)
        return PaginatedNotes(items=items, total=total, limit=limit, offset=offset)
