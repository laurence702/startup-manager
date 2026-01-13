# Startup Manager

A comprehensive application to track and manage startup ideas, designed for the "50 Days of Startups" challenge. This tool allows users to log concepts, create lean canvases, trace validation steps, and monitor progress milestones.

## Features

- **Idea Management**: data-rich tracking for startup concepts.
- **Lean Canvas**: Structured fields for Problem, Solution, USP, and Revenue streams.
- **Milestone Tracking**: Create and track milestones with due dates and completion status.
- **Authentication**: Secure user registration and login (JWT).
- **Backend**: built with FastAPI, SQLAlchemy, and Pydantic.
- **Frontend**: Vue.js 3 + Tailwind CSS (In Progress).

## Tech Stack

- **Backend**: Python 3.13, FastAPI, SQLite (Dev) / PostgreSQL (Prod), SQLAlchemy, Alembic.
- **Frontend**: Vue.js 3, Vite, Tailwind CSS, Pinia.
- **Infrastructure**: Docker, Docker Compose.

## Getting Started

### Prerequisites

- Docker & Docker Compose
- Python 3.13+ (for local development)
- Node.js 20+ (for frontend development)

### Running with Docker

1.  Clone the repository.
2.  Run `docker-compose up --build`.
3.  The API will be available at `http://localhost:8000`.

### Local Backend Development

1.  Navigate to `backend/`.
2.  Create a virtual environment: `python -m venv venv` & `source venv/bin/activate`.
3.  Install dependencies: `pip install -r requirements.txt`.
4.  Run the server: `uvicorn app.main:app --reload`.

## Testing

Run backend tests using Pytest:

```bash
cd backend
pytest
```
