from sqlalchemy.orm import Session
from . import models, schemas, auth

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_ideas(db: Session, skip: int = 0, limit: int = 100, user_id: int = None):
    return db.query(models.Idea).filter(models.Idea.owner_id == user_id).offset(skip).limit(limit).all()

def create_user_idea(db: Session, idea: schemas.IdeaCreate, user_id: int):
    # Pass all fields from schema to model
    db_idea = models.Idea(**idea.model_dump(), owner_id=user_id)
    db.add(db_idea)
    db.commit()
    db.refresh(db_idea)
    return db_idea

def get_idea(db: Session, idea_id: int, user_id: int):
    return db.query(models.Idea).filter(models.Idea.id == idea_id, models.Idea.owner_id == user_id).first()

def delete_idea(db: Session, idea_id: int):
    db_idea = db.query(models.Idea).filter(models.Idea.id == idea_id).first()
    if db_idea:
        db.delete(db_idea)
        db.commit()
    return db_idea

def update_idea(db: Session, idea_id: int, idea: schemas.IdeaUpdate):
    db_idea = db.query(models.Idea).filter(models.Idea.id == idea_id).first()
    if db_idea:
        update_data = idea.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_idea, key, value)
        db.commit()
        db.refresh(db_idea)
    return db_idea

def get_milestones(db: Session, idea_id: int):
    return db.query(models.Milestone).filter(models.Milestone.idea_id == idea_id).all()

def create_milestone(db: Session, milestone: schemas.MilestoneCreate, idea_id: int):
    db_milestone = models.Milestone(**milestone.model_dump(), idea_id=idea_id)
    db.add(db_milestone)
    db.commit()
    db.refresh(db_milestone)
    return db_milestone

def delete_milestone(db: Session, milestone_id: int):
    db_milestone = db.query(models.Milestone).filter(models.Milestone.id == milestone_id).first()
    if db_milestone:
        db.delete(db_milestone)
        db.commit()
    return db_milestone

def update_milestone(db: Session, milestone_id: int, milestone: schemas.MilestoneUpdate):
    db_milestone = db.query(models.Milestone).filter(models.Milestone.id == milestone_id).first()
    if db_milestone:
        update_data = milestone.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_milestone, key, value)
        db.commit()
        db.refresh(db_milestone)
    return db_milestone
