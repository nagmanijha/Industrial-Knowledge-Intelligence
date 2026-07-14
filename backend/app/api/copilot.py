from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from typing import Dict, Any, List
from app.models.query import ChatRequest, ChatResponse, ChatMessage
from app.copilot.chat_handler import chat_manager

router = APIRouter(prefix="/api/copilot", tags=["copilot"])

@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not request.session_id:
        request.session_id = chat_manager.create_session()
    return chat_manager.process_message(request.session_id, request.message)

@router.post("/sessions")
async def create_session():
    session_id = chat_manager.create_session()
    return {"session_id": session_id}

@router.get("/sessions/{session_id}/history", response_model=List[ChatMessage])
async def get_history(session_id: str):
    return chat_manager.get_history(session_id)

@router.get("/suggested-questions")
async def get_suggested_questions():
    return [
        "What is the current health of pump P-101?",
        "Are there any compliance gaps for OISD-116?",
        "Show me the failure history for the main compressor.",
        "Generate an RCA for the recent seal failure."
    ]

@router.websocket("/ws/{session_id}")
async def websocket_endpoint(websocket: WebSocket, session_id: str):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            response = chat_manager.process_message(session_id, data)
            await websocket.send_json(response.dict())
    except WebSocketDisconnect:
        print(f"Client disconnected from session {session_id}")



