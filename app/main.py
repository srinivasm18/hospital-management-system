from fastapi import FastAPI
from app.api.v1.router import api_router



app = FastAPI(
    title="Hospital Management System",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Hospital Management System API"
    }
    
app.include_router(
    api_router,
    prefix="/api/v1"
)