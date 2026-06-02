from fastapi import Depends
from fastapi.routing import APIRouter
from core.world import World
from services.session_service import SessionService


router = APIRouter()

def get_session_service():
    return SessionService()


@router.post("/play")
def play(session_id: str, user_input: str, session_service: SessionService = Depends(get_session_service)):
    session = session_service.get_session(session_id)
    if session:
        state, choices, image_url = session.update(user_input)
        session_service.update_world(session_id, session)
        return {
            "session_id": session_id,
            "state": state,
            "choices": choices,
            "image_url": image_url
        }
    else:
        return {"error": "Session not found"}
