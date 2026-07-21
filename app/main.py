from fastapi import FastAPI

from app.api.v1.router import api_router
from app.db.database import Base, engine

# Import models so SQLAlchemy registers them
from app.models.user import User
from app.models.patient import Patient

# Create all tables
Base.metadata.create_all(bind=engine)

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