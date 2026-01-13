from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import auth, ideas, milestones
from . import models, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Startup Manager API",
    description="API for managing startup ideas and tracking progress",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(ideas.router)
app.include_router(milestones.router)

@app.get("/")
async def root():
    return {"message": "Welcome to Startup Manager API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
