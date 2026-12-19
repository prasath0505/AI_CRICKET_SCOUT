import logging

from fastapi import APIRouter, HTTPException

from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import ChatService
from app.core.config import get_settings
from app.ai.guardrails.input_guard import GuardrailViolation


router = APIRouter(prefix="/chat", tags=["Chat"])

logger = logging.getLogger(__name__)

chat_service = ChatService()


@router.post("", response_model=ChatResponse)
async def chat(request: ChatRequest):

    try:
        answer = await chat_service.ask(request.question)

        return ChatResponse(
            answer=answer,
            model=get_settings().llm_model
        )

    except GuardrailViolation as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc)
        ) from exc

    except Exception as exc:
        logger.error(
            "Chat request failed: %s",
            type(exc).__name__
        )

        raise HTTPException(
            status_code=502,
            detail="Unable to generate AI response."
        ) from exc