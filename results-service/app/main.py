import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes.results import router as results_router


app = FastAPI(title="Results Service")

frontend_origin = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[frontend_origin],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(results_router)
