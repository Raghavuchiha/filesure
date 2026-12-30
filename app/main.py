from pathlib import Path

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.models import ValidationRequest, ValidationResponse
from app.services import process_batch

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(
    title="FileSure",
    description="Bulk CIN and LLPIN format validation with optional company-data lookup.",
    version="1.0.0",
)

app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static",
)
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
    )


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/validate", response_model=ValidationResponse)
def validate_identifiers(request: ValidationRequest):
    try:
        return process_batch(request.identifiers)
    except Exception:
        # Do not expose internal exception details to API clients.
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred during validation.",
        )
