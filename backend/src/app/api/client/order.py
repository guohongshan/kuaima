"""Client order routes."""
from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/order", tags=["client-order"])


class OrderListRequest(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=10, ge=1, le=100)
    status: str | None = None


class OrderItem(BaseModel):
    id: int
    order_no: str
    product_name: str
    amount: float
    status: str


class OrderListResponse(BaseModel):
    total: int
    items: list[OrderItem]


MOCK_ORDERS = [
    OrderItem(id=101, order_no="CLI20260001", product_name="年度会员", amount=299.0, status="paid"),
    OrderItem(id=102, order_no="CLI20260002", product_name="标准套餐", amount=99.0, status="pending"),
]


@router.post("/list", response_model=OrderListResponse)
def list_orders(payload: OrderListRequest) -> OrderListResponse:
    items = MOCK_ORDERS
    if payload.status:
        items = [order for order in items if order.status == payload.status]
    start = (payload.page - 1) * payload.page_size
    return OrderListResponse(
        total=len(items),
        items=items[start : start + payload.page_size],
    )
