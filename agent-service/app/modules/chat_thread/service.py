from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from .exceptions import ChatThreadNotFoundError
from .models import ChatThread
from .repository import ChatThreadRepository


class ChatThreadService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repository = ChatThreadRepository(session)

    async def create_chat_thread(self, user_id: int, title: str):
        chat_thread = ChatThread(user_id=user_id, title=title)
        # 用上下文管理,开启事务,运行完成,自动commit,出现异常,自动rollback
        async with self.session.begin():
            await self.repository.add_thread(chat_thread)
        return chat_thread

    async def list_by_user(self, user_id: int):
        return await self.repository.list_by_user(user_id)

    async def rename(self, thread_id: UUID, user_id: int, title: str)->ChatThread:
        async with self.session.begin():
            # 先判断当前会话是否属于当前用户
            chat_thread = await self.repository.find_owner(thread_id, user_id)
            if not chat_thread:
                raise ChatThreadNotFoundError
            # 修改会话标题
            chat_thread.title = title
            # 刷新数据,重新重数据库中查出最新值
            await self.session.flush()
            await self.session.refresh(chat_thread)
        return chat_thread

    async def delete(self, thread_id: UUID, user_id: int)->None:
        async with self.session.begin():
            chat_thread = await self.repository.find_owner(thread_id, user_id)
            if not chat_thread:
                raise ChatThreadNotFoundError
            await self.repository.delete(chat_thread)

