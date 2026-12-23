from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from sqlalchemy import text

from ..database import get_db, engine
from ..models import Candidate, Vote
from ..schemas import CandidateResponse, VoteCreate, VoteResponse


router = APIRouter()


@router.get("/candidates", response_model=list[CandidateResponse])
def get_candidates(db: Session = Depends(get_db)):
    try:
        return db.query(Candidate).order_by(Candidate.id).all()
    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable",
        )


@router.post("/votes", response_model=VoteResponse)
def cast_vote(vote_data: VoteCreate, db: Session = Depends(get_db)):
    try:
        candidate = (
            db.query(Candidate)
            .filter(Candidate.id == vote_data.candidate_id)
            .first()
        )

        if candidate is None:
            raise HTTPException(
                status_code=404,
                detail="Candidate not found",
            )

        vote = Vote(candidate_id=candidate.id)
        db.add(vote)
        db.commit()

        return {"message": "Vote cast successfully"}

    except HTTPException:
        raise
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=503,
            detail="Database is unavailable",
        )


@router.get("/health")
def health():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {"status": "healthy", "database": "connected"}

    except Exception:
        raise HTTPException(
            status_code=503,
            detail={"status": "unhealthy", "database": "disconnected"}
        )

@router.get("/live")
def liveness():
    return {"status": "alive"}
