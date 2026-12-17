
from fastapi import FastAPI

from backend.app.routes.health import router as health_router
from backend.app.routes.home import router as home_router

app = FastAPI(
    title="RevuDoc API",
    description="AI-Powered Technical Documentation Assistant",
    version="1.0.0"
)

app.include_router(home_router)
app.include_router(health_router)
