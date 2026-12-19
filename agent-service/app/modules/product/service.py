from decimal import Decimal

from sqlalchemy.ext.asyncio import AsyncSession

from .models import Product
from .repository import ProductRepository


class ProductService:
    def __init__(self, session: AsyncSession):
        self.session = session
        self.repository = ProductRepository(session)

    async def list_products(self, category: str | None = None) -> list[Product]:
        return await self.repository.find_by_category(category)

    async def list_candidates(
        self,
        categories: list[str],
        premium_min: Decimal | None,
        limit_per_category: int,
    ) -> list[Product]:
        candidates = []
        for category in dict.fromkeys(categories):
            result = await self.repository.find_limited_by_category(category, premium_min, limit_per_category)
            candidates.extend(result)
        return candidates