from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn

from api.models import router as models_router
from api.deployments import router as deployments_router
from api.inference import router as inference_router
from api.monitoring import router as monitoring_router
from core.database import init_db
from core.config import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown
    pass

app = FastAPI(
    title="Inferless Platform API",
    description="Serverless GPU inference platform - Deploy ML models in minutes",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(models_router, prefix="/api/v1/models", tags=["models"])
app.include_router(deployments_router, prefix="/api/v1/deployments", tags=["deployments"])
app.include_router(inference_router, prefix="/api/v1/inference", tags=["inference"])
app.include_router(monitoring_router, prefix="/api/v1/monitoring", tags=["monitoring"])

@app.get("/")
async def root():
    return {
        "message": "Inferless Platform API - Deploy ML Models in Minutes",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "inferless-api"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
