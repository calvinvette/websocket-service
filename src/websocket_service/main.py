"""WebSocket Service - Real-time transcription streaming."""
from fastapi import FastAPI, WebSocket

app = FastAPI(title="WebSocket Service", version="0.1.0")

@app.websocket("/ws/{transcription_id}")
async def websocket_endpoint(websocket: WebSocket, transcription_id: str):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            await websocket.send_text(f"Echo: {data}")
    except:
        await websocket.close()

@app.get("/health")
async def health():
    return {"status": "healthy"}
