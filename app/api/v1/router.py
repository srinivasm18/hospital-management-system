from fastapi import APIRouter

from app.api.v1.endpoints.auth import router as auth_router
from app.api.v1.endpoints.patient import router as patient_router

api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(patient_router)