from fastapi import APIRouter, WebSocket

router = APIRouter()

@router.websocket("/ws/voice")
async def voice_stream(websocket: WebSocket):
    await websocket.accept()

    while True:
        audio_chunk = await websocket.receive_bytes()

        transcript = "sample transcript"
        response_text = "How can I help you today?"
        audio_response = b"audio"

        await websocket.send_bytes(audio_response)
