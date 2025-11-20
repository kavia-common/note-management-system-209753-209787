# note-management-system-209753-209787

Notes Backend (FastAPI)
- Base URL (preview): See environment-provided URL, e.g., https://<host>:3001
- OpenAPI Docs: /docs
- Health: GET /

Endpoints
1) POST /notes
   - Create a note
   - Body: { "title": "My title", "content": "text" }
   - 201 Created -> Note

2) GET /notes
   - List notes with pagination and search
   - Query: q (optional), limit (default 20), offset (default 0)
   - 200 OK -> { items: [Note], total, limit, offset }

3) GET /notes/{id}
   - 200 OK -> Note
   - 404 if not found

4) PUT /notes/{id}
   - Body: { "title": "New", "content": "Updated" } (fields optional)
   - 200 OK -> Note
   - 404 if not found

5) DELETE /notes/{id}
   - 204 No Content on success
   - 404 if not found

Note Model
- id: uuid
- title: string (1..200)
- content: string (0..5000)
- created_at: datetime (UTC)
- updated_at: datetime (UTC)

Example curl
- Health
  curl -s https://<host>:3001/

- Create
  curl -s -X POST https://<host>:3001/notes \
    -H "Content-Type: application/json" \
    -d '{"title":"First Note","content":"Body"}'

- List
  curl -s "https://<host>:3001/notes?limit=10&offset=0&q=first"

- Get by ID
  curl -s https://<host>:3001/notes/<uuid>

- Update
  curl -s -X PUT https://<host>:3001/notes/<uuid> \
    -H "Content-Type: application/json" \
    -d '{"title":"Updated Title"}'

- Delete
  curl -s -X DELETE https://<host>:3001/notes/<uuid> -i