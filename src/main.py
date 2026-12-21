from fastapi import FastAPI  # pyright: ignore[reportMissingImports] routes
from src.routes import base

app = FastAPI()
app.include_router(base.base_router)