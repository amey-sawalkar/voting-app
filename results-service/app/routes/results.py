from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from sqlalchemy import text


from ..database import get_db, engine
from ..models import Candidate, Vote
from ..schemas import ResultResponse


router = APIRouter()


@router.get("/results", response_model=list[ResultResponse])
def get_results(db: Session = Depends(get_db)):
    try:
        rows = (
            db.query(
                Candidate.id.label("candidate_id"),
                Candidate.name.label("candidate_name"),
                func.count(Vote.id).label("vote_count"),
            )
            .outerjoin(Vote, Candidate.id == Vote.candidate_id)
            .group_by(Candidate.id, Candidate.name)
            .order_by(Candidate.id)
            .all()
        )

        return [
            {
                "candidate_id": row.candidate_id,
                "candidate_name": row.candidate_name,
                "vote_count": row.vote_count,
            }
            for row in rows
        ]

    except SQLAlchemyError:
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
