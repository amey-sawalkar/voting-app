import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes.voting import router as voting_router


app = FastAPI(title="Voting Service")

frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")

raise RuntimeError("Simulated application startup failure")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_origin],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(voting_router)
