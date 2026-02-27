from fastapi import APIRouter, UploadFile, File, Form
from .models import SolveResponse
from ..services.solver_service import solve_matrix_file
from pathlib import Path
import tempfile

router = APIRouter(prefix="/solver", tags=["solver"])

@router.post("/solve", response_model=SolveResponse)
async def solve_slae(
    file: UploadFile = File(...),
    method: str = Form("distributed"),
    workers: int = Form(4),
):
    suffix = Path(file.filename).suffix or ".txt"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    result = solve_matrix_file(tmp_path, method=method, workers=workers)
    return SolveResponse(**result)
