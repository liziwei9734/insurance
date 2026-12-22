from typing import Annotated
from uuid import UUID


from fastapi import APIRouter, Header, status, Response
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from app.modules.chat_thread.service import ChatThreadService
from .schemas import ChatThreadResponse, ChatThreadRequest
from ...infra.database import get_session

router = APIRouter(prefix="/api/v1/chat-threads", tags=["会话管理接口"])

async def get_service(
    session: AsyncSession = Depends(get_session),
) -> ChatThreadService:
    return ChatThreadService(session)

@router.post("", response_model=ChatThreadResponse)
async def create_chat_thread(
    request: ChatThreadRequest,
    user_id: Annotated[int, Header(alias="x-user-id")],
    service: ChatThreadService = Depends(get_service),
):
    return await service.create_chat_thread(user_id, request.title)

@router.get("", response_model=list[ChatThreadResponse])
async def list_chat_threads(
    user_id: Annotated[int, Header(alias="x-user-id")],
    service: ChatThreadService = Depends(get_service),
):
    """获取当前用户会话列表"""
    return await service.list_by_user(user_id)

@router.patch("/{thread_id}", response_model=ChatThreadResponse)
async def rename_chat_thread(
    thread_id: UUID,
    request: ChatThreadRequest,
    user_id: Annotated[int, Header(alias="x-user-id")],
    service: ChatThreadService = Depends(get_service),
):
    """重命名会话"""
    return await service.rename(thread_id, user_id, request.title)

@router.delete("/{thread_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_chat_thread(
    thread_id: UUID,
    user_id: Annotated[int, Header(alias="x-user-id")],
    service: ChatThreadService = Depends(get_service),
):
    """删除会话"""
    await service.delete(thread_id, user_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
