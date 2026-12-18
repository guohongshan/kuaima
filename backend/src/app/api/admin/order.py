"""Admin order routes."""
from fastapi import APIRouter
from pydantic import BaseModel, Field

router = APIRouter(prefix="/order", tags=["admin-order"])


class OrderListRequest(BaseModel):
    page: int = Field(default=1, ge=1)
    page_size: int = Field(default=10, ge=1, le=100)
    keyword: str | None = None


class OrderItem(BaseModel):
    id: int
    order_no: str
    customer: str
    amount: float
    status: str


class OrderListResponse(BaseModel):
    total: int
    items: list[OrderItem]


MOCK_ORDERS = [
    OrderItem(id=1, order_no="ADM20260001", customer="张三", amount=199.0, status="paid"),
    OrderItem(id=2, order_no="ADM20260002", customer="李四", amount=520.5, status="pending"),
    OrderItem(id=3, order_no="ADM20260003", customer="王五", amount=88.0, status="cancelled"),
]


@router.post("/list", response_model=OrderListResponse)
def list_orders(payload: OrderListRequest) -> OrderListResponse:
    items = MOCK_ORDERS
    if payload.keyword:
        keyword = payload.keyword.lower()
        items = [
            order
            for order in items
            if keyword in order.order_no.lower() or keyword in order.customer.lower()
        ]
    start = (payload.page - 1) * payload.page_size
    return OrderListResponse(
        total=len(items),
        items=items[start : start + payload.page_size],
    )
