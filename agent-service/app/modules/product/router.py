from decimal import Decimal

from fastapi import APIRouter, Query
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from .schemas import ProductResponse
from .service import ProductService
from ...infra.database import get_session

router = APIRouter(prefix="/api/v1/products", tags=["products"])

async def get_product_service(
    session: AsyncSession = Depends(get_session),
) -> ProductService:
    return ProductService(session)

@router.get("", response_model=list[ProductResponse])
async def list_products(
    category: str | None = None,
    service: ProductService = Depends(get_product_service),
) -> list[ProductResponse]:
    # 获取Service
    return await service.list_products(category)

@router.get("/candidates", response_model=list[ProductResponse])
async def list_candidates(
    categories: list[str] = Query(min_length=1),
    premium_min: Decimal | None = None,
    limit_per_category: int = 5,
    service: ProductService = Depends(get_product_service)
) -> list[ProductResponse]:
    return await service.list_candidates(categories, premium_min, limit_per_category)