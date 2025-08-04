from fastapi import APIRouter
from . import agent, ui

api_router = APIRouter()

api_router.include_router(agent.router)
api_router.include_router(ui.router)