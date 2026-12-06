from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from .engine import ModelError, solve

ROOT = Path(__file__).resolve().parent.parent
app = FastAPI(title="ARA 306 — CountLab", version="1.0.0", description="Combinatória e probabilidade discreta explicadas passo a passo")
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")

class Problem(BaseModel):
    operation: str = Field(max_length=24)
    n: int
    k: int | None = None
    repetition: bool = False
    p: float | None = None

@app.get("/")
def home():
    return FileResponse(ROOT / "static" / "index.html")

@app.get("/api/health")
def health():
    return {"status": "ok", "agent": "ARA 306", "version": "1.0.0"}

@app.post("/api/solve")
def calculate(problem: Problem):
    try:
        return solve(problem.model_dump())
    except ModelError as exc:
        raise HTTPException(status_code=422, detail=str(exc))
