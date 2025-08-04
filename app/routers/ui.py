from fastapi import APIRouter
from dependency import agent_manager  # Same shared instance

router = APIRouter(prefix="/ui", tags=["UI Controls"])

@router.post("/agent/create")
def create_thread():
    thread_id = agent_manager.create_thread()
    return {"thread_id": thread_id}
