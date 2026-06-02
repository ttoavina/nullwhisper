from pydantic import BaseModel

class AIOutpput(BaseModel):
    state_description: str
    choices: list[str]