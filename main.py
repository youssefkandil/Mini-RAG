from fastapi import FastAPI  # pyright: ignore[reportMissingImports]

app = FastAPI()

@app.get("/welcome")
def welcome():
    return {
        "message": "Hello, World!"
    }