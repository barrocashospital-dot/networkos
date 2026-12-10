from fastapi import FastAPI

from app.modules.devices.router import router as devices_router

app = FastAPI(title="NetworkOS API", version="0.1.0")
app.include_router(devices_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
