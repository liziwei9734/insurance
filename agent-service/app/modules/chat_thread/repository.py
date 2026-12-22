from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete

from .models import ChatThread


class ChatThreadRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add_thread(self, thread: ChatThread):
        self.session.add(thread)

    async def list_by_user(self, user_id: int)->list[ChatThread]:
        result = await self.session.scalars(
            select(ChatThread).where(ChatThread.user_id == user_id)
            .order_by(ChatThread.updated_at.desc(), ChatThread.created_at.asc())
        )
        return list(result.all())

    async def find_owner(self, thread_id: UUID, user_id: int) -> ChatThread | None:
        return await self.session.scalar(
            select(ChatThread).where(ChatThread.id == thread_id, ChatThread.user_id == user_id)
        )
    async def delete(self, chat_thread: ChatThread)->None:
        await self.session.delete(chat_thread)

