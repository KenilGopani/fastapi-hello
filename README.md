# FastAPI Hello

A tiny FastAPI service with two endpoints:

- `GET /` returns `{"message": "Hello, world!"}`
- `GET /health` returns `{"status": "ok"}`

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000 (interactive docs at `/docs`).

## Test

```bash
pytest
```
