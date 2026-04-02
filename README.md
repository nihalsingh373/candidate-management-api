# Candidate Management API

A FastAPI-based REST API for managing recruitment candidates.

## Setup

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API runs at: http://localhost:8000  
Interactive docs: http://localhost:8000/docs

---

## Endpoints

### POST /candidates — Create a candidate
```bash
curl -X POST http://localhost:8000/candidates \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe","email":"john@example.com","skill":"Python","status":"applied"}'
```

**Validations:**
- `email` must be a valid email address
- `status` must be one of: `applied`, `interview`, `selected`, `rejected`
- Duplicate emails are rejected with 400

---

### GET /candidates — List all candidates
```bash
# All candidates
curl http://localhost:8000/candidates

# Filter by status
curl "http://localhost:8000/candidates?status=interview"
```

---

### PUT /candidates/{id}/status — Update status
```bash
curl -X PUT http://localhost:8000/candidates/{id}/status \
  -H "Content-Type: application/json" \
  -d '{"status":"interview"}'
```

---

## Status Flow
```
applied → interview → selected
                    → rejected
```

## Response Shape
```json
{
  "id": "uuid-string",
  "name": "John Doe",
  "email": "john@example.com",
  "skill": "Python",
  "status": "applied"
}
```
