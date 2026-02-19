from fastapi import FastAPI, WebSocket
from app.services.stream import interview_session

app = FastAPI()

@app.websocket("/ws/interview")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    await interview_session(websocket)
