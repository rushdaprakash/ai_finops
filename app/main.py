import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from app.db import engine, Base
from app.api.v1.endpoints import router as api_v1_router
from app.config import BASE_DIR

# Initialize Database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI FinOps Gateway & Cost Optimization Platform",
    description="Enterprise API Gateway that inspects LLM prompts, dynamically routes requests to cost-efficient models, enforces budget policies, and tracks real-time savings.",
    version="2.0.0"
)

# Enable CORS for frontend client interactions
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include V1 REST API Router
app.include_router(api_v1_router)

# Mount Dashboard static files
DASHBOARD_DIR = BASE_DIR / "dashboard"
if DASHBOARD_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(DASHBOARD_DIR)), name="static")

@app.get("/")
def read_root():
    """
    Serves the product SaaS dashboard web application interface.
    """
    index_file = DASHBOARD_DIR / "index.html"
    if index_file.exists():
        return FileResponse(str(index_file))
    return {
        "status": "online",
        "service": "AI FinOps Gateway & Cost Optimization Platform",
        "docs_url": "/docs",
        "version": "2.0.0"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "AI FinOps Gateway"}
