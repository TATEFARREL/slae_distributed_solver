from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes_solver import router as solver_router

app = FastAPI(title="Distributed SLAE Solver API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(solver_router)
