from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from typing import List, Optional
import os
# Fix imports for when running as module vs script
try:
    from models import Launch
    from mock_data import generate_mock_data
except ImportError:
    from .models import Launch
    from .mock_data import generate_mock_data

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health-scorecard", response_model=List[Launch])
def get_scorecard(date: Optional[str] = None, role: Optional[str] = None):
    return generate_mock_data()

# Serve frontend
# Check various paths for flexibility (local dev vs docker)
frontend_paths = [
    "../frontend/dist",
    "frontend/dist",
    "/app/frontend/dist"
]

mounted = False
for path in frontend_paths:
    if os.path.exists(path):
        app.mount("/", StaticFiles(directory=path, html=True), name="static")
        mounted = True
        break

if not mounted:
    @app.get("/")
    def read_root():
        return {"message": "Product Health Dashboard API (Frontend not found. Did you run 'npm run build'?)"}
