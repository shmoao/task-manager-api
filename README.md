# Task Manager REST API

A clean, fully documented REST API for managing tasks — built with **Python** and **FastAPI**.

Supports full CRUD operations with persistent SQLite storage and auto-generated interactive API docs.

---

## Features

- Create, read, update, and delete tasks
- Filter tasks by status (`todo`, `in_progress`, `done`)
- Persistent storage with SQLite (no setup required)
- Auto-generated Swagger UI at `/docs`
- Input validation and structured error responses

---

## Tech Stack

- **Python 3.10+**
- **FastAPI** — modern, fast web framework
- **SQLite** — lightweight embedded database
- **Pydantic** — data validation
- **Uvicorn** — ASGI server

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/task-manager-api.git
cd task-manager-api
```

### 2. Install dependencies

```bash
pip install fastapi uvicorn
```

### 3. Run the server

```bash
uvicorn main:app --reload
```

The API will be live at `http://localhost:8000`

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/tasks` | List all tasks |
| `GET` | `/tasks/{id}` | Get a task by ID |
| `POST` | `/tasks` | Create a new task |
| `PUT` | `/tasks/{id}` | Update a task |
| `DELETE` | `/tasks/{id}` | Delete a task |

### Example: Create a task

```bash
curl -X POST http://localhost:8000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "status": "todo"}'
```

### Example response

```json
{
  "id": 1,
  "title": "Buy groceries",
  "status": "todo",
  "created_at": "2025-05-01T10:30:00"
}
```

---

## Interactive Docs

FastAPI generates interactive documentation automatically.
Open your browser at:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

---

## Project Structure

```
task-manager-api/
├── main.py          # FastAPI app and routes
├── models.py        # Pydantic data models
├── database.py      # SQLite connection and helpers
└── README.md
```

---

## What I Learned

- Designing RESTful APIs following HTTP conventions
- Using FastAPI's dependency injection and Pydantic validation
- Working with SQLite for lightweight persistent storage
- Structuring a backend project cleanly across multiple files
