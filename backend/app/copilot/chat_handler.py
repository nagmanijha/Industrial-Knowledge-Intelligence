from datetime import datetime
import uuid
from typing import List, Dict
from app.models.query import ChatMessage, ChatResponse
from app.copilot.rag_engine import rag_engine

class ChatSession:
    def __init__(self, session_id: str):
        self.session_id = session_id
        self.history: List[ChatMessage] = []
        self.created_at = datetime.now()

class ChatManager:
    def __init__(self):
        self.sessions: Dict[str, ChatSession] = {}

    def create_session(self) -> str:
        session_id = str(uuid.uuid4())
        self.sessions[session_id] = ChatSession(session_id)
        return session_id

    def get_session(self, session_id: str) -> ChatSession:
        if session_id not in self.sessions:
            self.sessions[session_id] = ChatSession(session_id)
        return self.sessions[session_id]

    def process_message(self, session_id: str, message: str) -> ChatResponse:
        session = self.get_session(session_id)
        
        # Add user msg
        session.history.append(ChatMessage(
            role="user",
            content=message,
            timestamp=datetime.now()
        ))
        
        # Get response
        context = rag_engine.retrieve_context(message)
        response = rag_engine.generate_response(message, context, session.history)
        
        # Add assistant msg
        session.history.append(ChatMessage(
            role="assistant",
            content=response.response,
            sources=response.sources,
            confidence=response.confidence,
            timestamp=datetime.now()
        ))
        
        return response

    def get_history(self, session_id: str) -> List[ChatMessage]:
        return self.get_session(session_id).history

chat_manager = ChatManager()


