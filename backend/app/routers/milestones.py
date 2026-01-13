from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from .. import crud, schemas, database, models, auth

router = APIRouter(
    prefix="/ideas/{idea_id}/milestones",
    tags=["milestones"],
    dependencies=[Depends(auth.get_current_user)]
)

@router.post("/", response_model=schemas.Milestone)
def create_milestone(
    idea_id: int,
    milestone: schemas.MilestoneCreate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Verify idea ownership
    db_idea = crud.get_idea(db, idea_id=idea_id, user_id=current_user.id)
    if not db_idea:
        raise HTTPException(status_code=404, detail="Idea not found")
        
    return crud.create_milestone(db=db, milestone=milestone, idea_id=idea_id)

@router.get("/", response_model=List[schemas.Milestone])
def read_milestones(
    idea_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Verify idea ownership
    db_idea = crud.get_idea(db, idea_id=idea_id, user_id=current_user.id)
    if not db_idea:
        raise HTTPException(status_code=404, detail="Idea not found")

    return crud.get_milestones(db=db, idea_id=idea_id)

@router.put("/{milestone_id}", response_model=schemas.Milestone)
def update_milestone(
    idea_id: int,
    milestone_id: int,
    milestone: schemas.MilestoneUpdate,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Verify idea ownership
    db_idea = crud.get_idea(db, idea_id=idea_id, user_id=current_user.id)
    if not db_idea:
        raise HTTPException(status_code=404, detail="Idea not found")

    # Verify milestone belongs to idea (implicit by structure, but good to check)
    # CRUD update logic simply finds milestone by ID. 
    # We should ensure the milestone actually belongs to the user's idea.
    db_milestone = crud.update_milestone(db=db, milestone_id=milestone_id, milestone=milestone)
    if not db_milestone:
        raise HTTPException(status_code=404, detail="Milestone not found")
    
    # Ideally check db_milestone.idea_id == idea_id
    if db_milestone.idea_id != idea_id:
         raise HTTPException(status_code=404, detail="Milestone not part of this idea")

    return db_milestone

@router.delete("/{milestone_id}", response_model=schemas.Milestone)
def delete_milestone(
    idea_id: int,
    milestone_id: int,
    db: Session = Depends(database.get_db),
    current_user: models.User = Depends(auth.get_current_user)
):
    # Verify idea ownership
    db_idea = crud.get_idea(db, idea_id=idea_id, user_id=current_user.id)
    if not db_idea:
        raise HTTPException(status_code=404, detail="Idea not found")

    db_milestone = crud.delete_milestone(db=db, milestone_id=milestone_id)
    if not db_milestone:
        raise HTTPException(status_code=404, detail="Milestone not found")
        
    if db_milestone.idea_id != idea_id:
         raise HTTPException(status_code=404, detail="Milestone not part of this idea")

    return db_milestone
