from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from core.recract_client import generate_image
from models.ai_output_schema import AIOutpput



class World:
    def __init__(self, prompt, llm_model="gpt-4.1-mini", temperature=0.7):
        self.prompt = prompt
        self.history = [SystemMessage(content=prompt)]
        self.llm = ChatOpenAI(
            model=llm_model,
            temperature=temperature
        )
        self.structured_llm = self.llm.with_structured_output(AIOutpput)

    def start(self):
        print("Starting the world")
        self.history.append(HumanMessage(content="Commence l'histoire"))
        print("Calling llm...")
        ai_response : AIOutpput = self.structured_llm.invoke(self.history)
        print("LLM call OK, generating image...")
        image_url = generate_image(ai_response.state_description)
        print("Image generated:", image_url)
        self.history.append(AIMessage(content=ai_response.state_description))
        return ai_response.state_description, ai_response.choices, image_url

    def update(self, user_response):
        print("User response:", user_response)
        self.history.append(HumanMessage(content=user_response))

        print("Calling llm...")
        ai_response : AIOutpput = self.structured_llm.invoke(self.history)
        print("LLM call OK, generating image...")
        image_url = generate_image(ai_response.state_description)
        print("Image generated:", image_url)
        self.history.append(AIMessage(content=ai_response.state_description))
        return ai_response.state_description, ai_response.choices, image_url
    
    # all infos to save about the world
    def to_dict(self):
        return {
            "prompt": self.prompt,
            "llm_model": self.llm.model,
            "temperature": self.llm.temperature,
            "history": [{"type": message.type, "content": message.content} for message in self.history]
        }
    
    @staticmethod
    def from_dict(data):
        world = World(data["prompt"], data["llm_model"], data["temperature"])
        world.history = []
        for message in data["history"]:
            if message["type"] == "system":
                world.history.append(SystemMessage(content=message["content"]))
            elif message["type"] == "human":
                world.history.append(HumanMessage(content=message["content"]))
            elif message["type"] == "ai":
                world.history.append(AIMessage(content=message["content"]))
        return world
