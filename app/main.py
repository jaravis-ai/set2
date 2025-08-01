import uvicorn
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse
from typing import List, Optional 
import uuid
from app.controllers import AgentManager 
from app.routers import api_router
from pydantic import BaseModel


app = FastAPI(title="Bank Statement Analysis API")


# Attaching the api router with the main router.
app.include_router(api_router)

class RunAgentRequest(BaseModel):
    topic: str
    stop_after: Optional[List[str]] = None

@app.post("/agent/{thread_id}/run"):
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
    
    # Simulate running the agent
    try:
        results = AgentManager().run_agent(
        thread_id=thread_id,
        topic=request.topic,
        stop_after=request.stop_after or []
        )
        return {'thread_id': thread_id, 'status': 'Agent run initiated', 'results': results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error running agent: {str(e)}")

@app.get("/", include_in_schema=False)
async def root():
    return RedirectResponse(url='/docs')


if __name__ == '__main__':
    uvicorn.run('main:app', host='localhost', port=8000, reload=True)
