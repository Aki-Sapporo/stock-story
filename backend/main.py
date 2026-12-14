from fastapi import FastAPI

app = FastAPI(title="Stock Story API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
