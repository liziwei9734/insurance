from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.product.models import Product


class ProductRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def find_by_category(self, category: str | None = None) -> list[Product]:
        # 组装查询条件
        # 默认只查询active状态的产品
        conditions = [Product.status == "active"]
        if category:
            conditions.append(Product.category == category)
        # 查询产品列表
        products = await self.session.scalars(
            select(Product).where(*conditions).order_by(Product.id.asc())
        )
        return list(products.all())

    async def find_limited_by_category(
        self,
        category: str,
        premium_min: Decimal | None,
        limit_per_category: int = 5,
    ) -> list[Product]:
        # 组装查询条件
        conditions = [Product.status == "active", Product.category == category]
        if premium_min:
            conditions.append(Product.min_premium < premium_min)
        # 查询产品列表
        products = await self.session.scalars(
            select(Product).where(*conditions)
            .order_by(Product.min_premium.asc().nullslast(),Product.id.asc())
            .limit(limit_per_category)
        )
        return list(products.all())
