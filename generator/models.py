from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal


@dataclass(frozen=True)
class User:
    user_id: int
    registered_at: datetime
    city: str


@dataclass(frozen=True)
class Category:
    category_id: int
    category_name: str


@dataclass(frozen=True)
class Product:
    product_id: int
    category_id: int
    product_name: str
    list_price: Decimal


@dataclass(frozen=True, kw_only=True)
class Event:
    event_id: str
    user_id: int | None
    event_timestamp: datetime
    ingested_at: datetime
    event_type: str
    product_id: int | None = None
    quantity: int | None = None
    price: Decimal | None = None
    order_id: str | None = None
    device_type: str
    traffic_source: str
