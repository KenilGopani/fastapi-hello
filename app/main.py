from fastapi import FastAPI

app = FastAPI(title="FastAPI Hello")


@app.get("/")
def read_root() -> dict:
    return {"message": "Hello, world!"}


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
