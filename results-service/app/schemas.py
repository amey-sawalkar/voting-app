from pydantic import BaseModel


class ResultResponse(BaseModel):
    candidate_id: int
    candidate_name: str
    vote_count: int
