from pydantic import BaseModel

class SolveRequest(BaseModel):
    workers: int = 4
    method: str = "distributed"  # "distributed" | "gauss" | "jordan"

class SolveResponse(BaseModel):
    n: int
    method: str
    workers: int
    solution: list[float]
    elapsed_seconds: float
    residual_norm: float
