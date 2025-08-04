from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid

from dependency import agent_manager



router = APIRouter(prefix="/agent", tags=["LangGraph Agent"])

class RunAgentRequest(BaseModel):
    topic: str
    stop_after: Optional[List[str]] = None

@router.post("/{thread_id}/run")
async def run_agent(thread_id: str, request: RunAgentRequest):
    
    """
    Run an agent with the specified thread ID and request parameters.
    
    Args:
        thread_id (str): The unique identifier for the agent thread.
        request (RunAgentRequest): The request body containing the topic and optional stop phrases.
        
    Returns:
        dict: A response containing the thread ID and status.
    """
    if not uuid.UUID(thread_id, version=4):
        raise HTTPException(status_code=400, detail="Invalid thread ID format")
    
    try:
        results = agent_manager.run_agent(
            thread_id=thread_id,
            topic=request.topic,
            stop_after=request.stop_after or []
        )
        return {"status": "success", "outputs": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    