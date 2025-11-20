from __future__ import annotations

from datetime import datetime
from typing import Dict, List, Optional, Tuple
from uuid import UUID

from ..models import Note, NoteCreate, NoteUpdate


class InMemoryNotesRepository:
    """In-memory repository for Notes. This is a simple data access layer that can be replaced by a DB-backed implementation."""

    def __init__(self) -> None:
        # Internal storage keyed by UUID
        self._store: Dict[UUID, Note] = {}

    # PUBLIC_INTERFACE
    def create(self, data: NoteCreate) -> Note:
        """Create and store a new note."""
        note = Note(title=data.title, content=data.content)
        self._store[note.id] = note
        return note

    # PUBLIC_INTERFACE
    def get(self, note_id: UUID) -> Optional[Note]:
        """Retrieve a note by ID, return None if not found."""
        return self._store.get(note_id)

    # PUBLIC_INTERFACE
    def update(self, note_id: UUID, data: NoteUpdate) -> Optional[Note]:
        """Update a note. Returns the updated note or None if not found."""
        existing = self._store.get(note_id)
        if not existing:
            return None
        updated = existing.model_copy()
        if data.title is not None:
            updated.title = data.title
        if data.content is not None:
            updated.content = data.content
        updated.updated_at = datetime.utcnow()
        self._store[note_id] = updated
        return updated

    # PUBLIC_INTERFACE
    def delete(self, note_id: UUID) -> bool:
        """Delete a note by ID. Returns True if deleted, False if not found."""
        return self._store.pop(note_id, None) is not None

    # PUBLIC_INTERFACE
    def list(
        self,
        q: Optional[str] = None,
        limit: int = 20,
        offset: int = 0,
    ) -> Tuple[List[Note], int]:
        """List notes with optional case-insensitive search over title/content, plus pagination.

        Returns a tuple of (items, total_matching).
        """
        items = list(self._store.values())
        if q:
            needle = q.lower()
            items = [
                n for n in items
                if needle in n.title.lower() or needle in n.content.lower()
            ]
        total = len(items)
        # Stable order: newest updated first
        items.sort(key=lambda n: (n.updated_at, n.created_at), reverse=True)
        # Pagination slice
        slice_items = items[offset: offset + limit] if limit >= 0 else items[offset:]
        return slice_items, total
