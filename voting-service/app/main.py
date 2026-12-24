import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes.voting import router as voting_router

# Simulate a startup failure if the environment variable is set to "true"
if os.getenv("SIMULATE_STARTUP_FAILURE") == "true":
    raise RuntimeError("Simulated startup failure")


app = FastAPI(title="Voting Service")

frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")


app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_origin],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(voting_router)
