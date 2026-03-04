from fastapi import APIRouter
from app.api.endpoints import url, url_public


api_router = APIRouter()


api_router.include_router(url.router)
api_router.include_router(url_public.router)