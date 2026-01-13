# Backend Architecture

The Startup Manager backend is built using **FastAPI**, following a layered architecture pattern to ensure separation of concerns, scalability, and maintainability.

## Directory Structure

```
backend/
├── app/
│   ├── routers/        # API Endpoints (Controllers)
│   │   ├── auth.py
│   │   ├── ideas.py
│   │   └── milestones.py
│   ├── auth.py         # Authentication utilities (JWT, Hashing)
│   ├── crud.py         # Database operations (Repository layer)
│   ├── database.py     # Database connection and session management
│   ├── main.py         # Application entry point & wiring
│   ├── models.py       # SQLAlchemy Database Models
│   └── schemas.py      # Pydantic Schemas (Data Transfer Objects)
├── tests/              # Pytest suite
└── requirements.txt
```

## Data Flow

1.  **Request**: An incoming HTTP request hits `main.py` and is routed to the appropriate `router`.
2.  **Validation**: The router uses **Pydantic Schemas** (`schemas.py`) to validate the request body and query parameters.
3.  **Authentication**: Protected endpoints verify the JWT token using `auth.py` dependencies.
4.  **Logic**: The router calls functions in `crud.py` to perform business logic and database interactions.
5.  **Database**: `crud.py` uses **SQLAlchemy Models** (`models.py`) to query or update the database via the session (`database.py`).
6.  **Response**: The result is returned to the router, converted to a Pydantic schema, and sent back as a JSON response.

## Key Components

### Models (`models.py`)
Defines the database schema using SQLAlchemy ORM.
- `User`: Handles user credentials and relationships.
- `Idea`: Core entity containing startup details, including Lean Canvas fields.
- `Milestone`: Sub-tasks or goals linked to an Idea.

### Schemas (`schemas.py`)
Defines the API interface using Pydantic. These classes ensure strict type checking for requests and responses. Configured with `from_attributes=True` (formerly `orm_mode`) to interact seamlessly with ORM objects.

### CRUD (`crud.py`)
Abstracts all database access. This layer contains functions like `create_user`, `get_ideas`, `create_milestone`, etc. It knows nothing about HTTP requests, only Pydantic schemas and database models.

### Routers (`routers/`)
Handles the HTTP layer.
- `auth.py`: Login (`/token`) and Signup (`/users`).
- `ideas.py`: CRUD for Ideas (`/ideas`).
- `milestones.py`: Sub-resource for Ideas (`/ideas/{id}/milestones`).

## Authentication
Uses OAuth2 with Password Flow and Bearer Tokens.
- **Signup**: Hashes passwords using `bcrypt`.
- **Login**: Issues a JWT access token.
- **Protection**: `get_current_user` dependency enforces valid tokens on private routes.
