
import os
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

recraft_client = OpenAI(
    base_url="https://external.api.recraft.ai/v1",
    api_key=os.environ.get("RECRAFT_API_KEY", None)
)

def generate_image(prompt):

    prompt = """
    Genere une image de bande dessinée représentant la scène suivante : """ + prompt + """
    L'image doit être colorée, détaillée et immersive, avec un style de bande dessinée sombre et atmosphérique, adapté à une histoire d'horreur psychologique. L'image doit capturer l'ambiance inquiétante et mystérieuse de la scène, avec des éléments visuels qui renforcent la tension et l'atmosphère du récit.
    """

    response = recraft_client.images.generate(
        model="recraftv4_1",
        prompt=prompt
    )
    return response.data[0].url