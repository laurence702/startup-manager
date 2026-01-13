from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import crud, schemas, database, models, auth

router = APIRouter(
    prefix="/ideas",
    tags=["ideas"],
    dependencies=[Depends(auth.get_current_user)]
)

@router.post("/", response_model=schemas.Idea)
def create_idea(
    idea: schemas.IdeaCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    return crud.create_user_idea(db=db, idea=idea, user_id=current_user.id)

@router.get("/", response_model=List[schemas.Idea])
def read_ideas(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Only return ideas belonging to the current user
    ideas = crud.get_ideas(db, skip=skip, limit=limit, user_id=current_user.id)
    return ideas

@router.get("/{idea_id}", response_model=schemas.Idea)
def read_idea(
    idea_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    db_idea = crud.get_idea(db, idea_id=idea_id, user_id=current_user.id)
    if db_idea is None:
        raise HTTPException(status_code=404, detail="Idea not found")
    return db_idea

@router.put("/{idea_id}", response_model=schemas.Idea)
def update_idea(
    idea_id: int,
    idea: schemas.IdeaUpdate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Check ownership
    db_idea = crud.get_idea(db, idea_id=idea_id, user_id=current_user.id)
    if db_idea is None:
         raise HTTPException(status_code=404, detail="Idea not found")
    
    return crud.update_idea(db=db, idea_id=idea_id, idea=idea)

@router.delete("/{idea_id}", response_model=schemas.Idea)
def delete_idea(
    idea_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Check ownership
    db_idea = crud.get_idea(db, idea_id=idea_id, user_id=current_user.id)
    if db_idea is None:
         raise HTTPException(status_code=404, detail="Idea not found")
    
    return crud.delete_idea(db=db, idea_id=idea_id)
