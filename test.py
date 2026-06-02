from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
import os

from core.world import World
from prompt import SYSTEM
load_dotenv()


print("Starting the game...")
print("openai key:", os.getenv("OPENAI_API_KEY"))


if __name__ == "__main__":
    world = World(SYSTEM)
    start_value = world.start()
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print(start_value[0])
        last_choices = start_value[1]
        for i, choice in enumerate(start_value[1]):
            print(f"{i+1}. {choice}")

        user_input = input("Votre choix: ")
        if user_input.isdigit() and 1 <= int(user_input) <= len(last_choices):
            user_input = start_value[1][int(user_input)-1]

        start_value = world.update(user_input)