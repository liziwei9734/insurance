from collections.abc import AsyncGenerator
from sqlalchemy import text
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)

from app.core.config import settings
from app.core.logging import get_logger

logger = get_logger(__name__)

# 数据库连接地址
if not settings.db or not settings.db.url:
    raise RuntimeError("db.url未配置,初始化数据库失败!")
DATABASE_URL = settings.db.url

# 创建异步数据库引擎
engine: AsyncEngine = create_async_engine(
    DATABASE_URL,
    echo=settings.db.echo,  # 是否开启SQL日志
    pool_size=settings.db.pool_size,  # 连接池大小
    max_overflow=settings.db.max_overflow,  # 连接池最大溢出数
    pool_recycle=settings.db.pool_recycle,  # 连接池回收时间
    pool_pre_ping=True,  # 是否在获取连接时进行预检查
)

# 创建异步Session工厂
AsyncSessionFactory = async_sessionmaker(
    bind=engine,
    autoflush=False,  # 执行查询前部自动flush
    expire_on_commit=False,  # commit后保留ORM对象中的属性值
)


# 获取session工具
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """为每一个FastAPI请求创建独立的AsyncSession,适用于依赖注入."""
    async with AsyncSessionFactory() as session:
        yield session


# 释放数据库连接池
async def close_database() -> None:
    """关闭数据库引擎并释放数据库连接池中的连接.用于关闭时调用."""
    await engine.dispose()
    logger.info("数据库连接池已关闭~")


# 数据库健康检查
async def check_database() -> None:
    async with engine.connect() as connection:
        await connection.execute(text("SELECT 1"))
    logger.info("数据库连接线初始化成功~✅")
