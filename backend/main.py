import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.api import documents, copilot, maintenance, compliance, knowledge_graph, dashboard
from config import settings
from data.seed_knowledge_graph import seed_data

app = FastAPI(title="NEXUS IQ Backend", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.FRONTEND_URL, "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

app.include_router(documents.router)
app.include_router(copilot.router)
app.include_router(maintenance.router)
app.include_router(compliance.router)
app.include_router(knowledge_graph.router)
app.include_router(dashboard.router)

@app.on_event("startup")
async def startup_event():
    seed_data()
    print("Application startup complete. MOCK MODE is", "OFF" if settings.GOOGLE_API_KEY else "ON")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host=settings.BACKEND_HOST, port=settings.BACKEND_PORT, reload=True)
