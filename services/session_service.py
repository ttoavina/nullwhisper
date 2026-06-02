from core.world import World
import pickle
import os
import uuid

class SessionService:
    def __init__(self):
        self.sessions : dict[str, World] = {}

    def create_session(self, prompt, llm_model="gpt-4.1-mini", temperature=0.7):
        session_id = str(uuid.uuid4())
        world = World(prompt, llm_model, temperature)
        state, choices, image_url = world.start()
        with open(f"sessions/{session_id}.pkl", "wb") as f:
            pickle.dump(world.to_dict(), f)
        return session_id, state, choices, image_url

    def get_session(self, session_id) -> World | None:
        session_path = f"sessions/{session_id}.pkl"
        if not os.path.exists(session_path):
            return None

        with open(session_path, "rb") as f:
            world = pickle.load(f)
            return World.from_dict(world)

    def  update_world(self, session_id, world: World):
        with open(f"sessions/{session_id}.pkl", "wb") as f:
            pickle.dump(world.to_dict(), f)
            return True
        return False
    
    def get_all_sessions(self):
        sessions = []
        for filename in os.listdir("sessions"):
            if filename.endswith(".pkl"):
                with open(f"sessions/{filename}", "rb") as f:
                    world = pickle.load(f)
                    sessions.append({
                        "session_id": filename.removesuffix(".pkl"),
                        "world": world
                    })
        return sessions
