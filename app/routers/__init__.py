from fastapi import APIRouter
from controllers.agent import AgentManager
from . import ui_router


api_router = APIRouter(prefix="/api/v1")
api_router.include_router(ui_router(AgentManager()), prefix="/ui", tags=["UI"])