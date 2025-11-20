from __future__ import annotations

from datetime import datetime
from typing import Optional, List
from uuid import UUID, uuid4

from pydantic import BaseModel, Field, field_validator


# PUBLIC_INTERFACE
class HealthResponse(BaseModel):
    """Response model for health endpoint."""
    status: str = Field(..., description="Service health status, e.g. 'ok'.")


# PUBLIC_INTERFACE
class NoteBase(BaseModel):
    """Base schema for Note with common fields."""
    title: str = Field(..., min_length=1, max_length=200, description="Title of the note (1..200 chars).")
    content: str = Field("", max_length=5000, description="Content/body of the note (0..5000 chars).")

    @field_validator("title")
    @classmethod
    def strip_title(cls, v: str) -> str:
        s = v.strip()
        if not s:
            raise ValueError("title cannot be empty/whitespace")
        return s

    @field_validator("content")
    @classmethod
    def normalize_content(cls, v: str) -> str:
        return v if v is not None else ""


# PUBLIC_INTERFACE
class NoteCreate(NoteBase):
    """Schema for creating a note."""
    pass


# PUBLIC_INTERFACE
class NoteUpdate(BaseModel):
    """Schema for updating a note. All fields optional."""
    title: Optional[str] = Field(None, min_length=1, max_length=200, description="Updated title.")
    content: Optional[str] = Field(None, max_length=5000, description="Updated content/body.")

    @field_validator("title")
    @classmethod
    def strip_title(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return v
        s = v.strip()
        if not s:
            raise ValueError("title cannot be empty/whitespace")
        return s


# PUBLIC_INTERFACE
class Note(NoteBase):
    """Complete Note representation."""
    id: UUID = Field(default_factory=uuid4, description="Unique Note identifier (UUID).")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Creation timestamp (UTC).")
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="Last update timestamp (UTC).")


# PUBLIC_INTERFACE
class PaginatedNotes(BaseModel):
    """Paginated response for listing notes."""
    items: List[Note] = Field(..., description="List of notes for the current page slice.")
    total: int = Field(..., description="Total number of notes matching the query.")
    limit: int = Field(..., description="Requested page size (items per page).")
    offset: int = Field(..., description="Requested offset (starting index).")
