from fastapi import Depends
from fastapi.routing import APIRouter
from core.world import World
from prompt import SYSTEM
from services.session_service import SessionService


router = APIRouter()

def get_session_service():
    return SessionService()



@router.post("/create_session")
def create_session(prompt: str= SYSTEM, llm_model: str = "gpt-4.1-mini", temperature: float = 0.7, session_service: SessionService = Depends(get_session_service)):
    session_id, state, choices, image_url = session_service.create_session(prompt, llm_model, temperature)
    return {"session_id": session_id, "state": state, "choices": choices, "image_url": image_url}


@router.get("/get_session/{session_id}")
def get_session(session_id: str, session_service: SessionService = Depends(get_session_service)):
    session = session_service.get_session(session_id)
    if session:
        return {"session_id": session_id, "session": session}
    else:
        return {"error": "Session not found"}
    

@router.get("/get_all_sessions")
def get_all_sessions(session_service: SessionService = Depends(get_session_service)):
    sessions = session_service.get_all_sessions()
    return {"sessions": sessions}
