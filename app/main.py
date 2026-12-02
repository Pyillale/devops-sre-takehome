"""HTTP application for the DevOps take-home service."""

from fastapi import FastAPI

app = FastAPI(title="DevOps Take-Home Service")


@app.get("/health", tags=["health"])
def health() -> dict[str, str]:
    """Report that the application process is ready to serve requests."""
    return {"status": "ok"}


@app.get("/", tags=["service"])
def index() -> dict[str, str]:
    """Return a small response proving the service is reachable."""
    return {"message": "DevOps take-home service is running"}
