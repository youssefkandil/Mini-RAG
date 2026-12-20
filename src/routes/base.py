from fastapi import FastAPI, APIRouter  # pyright: ignore[reportMissingImports]
import os

base_router = APIRouter(
    prefix="/api/v1",
    tags= ["api_v1"],
)

@base_router.get("/")
async def welcome():
    app_name=os.getenv("APP_NAME")
    app_version=os.getenv("APP_VERSION")
    return {
        "APP_Name": app_name,
        "APP_Version": app_version,
    }