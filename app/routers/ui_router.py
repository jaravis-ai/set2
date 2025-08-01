from fastapi import APIRouter
from app.controllers.agent import AgentManager

def ui_router(agent_manager: AgentManager) -> APIRouter:
    """
    Creates a router for the UI endpoints.
    
    Args:
        agent_manager (AgentManager): The agent manager instance to handle agent-related operations.
        
    Returns:
        APIRouter: The configured router for UI endpoints.
    """
    router = APIRouter(prefix="/ui", tags=["UI"])

    # Define your UI-related endpoints here using the agent_manager
    # Example:
    @router.get("/agent/create")
    def get_agents():
        thread_id = agent_manager.create_thread()
        return {"thread_id": thread_id}
    return router
