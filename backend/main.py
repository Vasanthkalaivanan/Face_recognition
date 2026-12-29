from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

frontend = Path(__file__).resolve().parents[1] / "frontend"

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.mount("/", StaticFiles(directory=frontend, html=True), name="frontend")
