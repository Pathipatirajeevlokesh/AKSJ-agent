from fastapi import APIRouter, WebSocket

router = APIRouter()


@router.websocket("/ws")
async def websocket_placeholder(websocket: WebSocket) -> None:
    await websocket.accept()
    await websocket.send_json({"message": "WebSocket foundation ready"})
    await websocket.close()
