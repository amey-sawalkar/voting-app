from pydantic import BaseModel


class CandidateResponse(BaseModel):
    id: int
    name: str


class VoteCreate(BaseModel):
    candidate_id: int


class VoteResponse(BaseModel):
    message: str
