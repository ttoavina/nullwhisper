from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from api import session_router, world_router
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

app.include_router(session_router.router)
app.include_router(world_router.router)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
def read_index():
    return FileResponse("static/index.html")

