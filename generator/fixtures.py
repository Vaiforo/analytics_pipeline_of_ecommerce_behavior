from datetime import UTC, datetime
from decimal import Decimal
from dataclasses import replace

from generator.models import Category, Event, Product, User

USER_42 = User(
    user_id=42,
    registered_at=datetime(2024, 12, 15, 10, 0, tzinfo=UTC),
    city="Омск"
)

USER_43 = User(
    user_id=43,
    registered_at=datetime(2024, 12, 20, 14, 30, tzinfo=UTC),
    city="Москва",
)

CATEGORY_10 = Category(
    category_id=10,
    category_name="Электроника",
)

PRODUCT_101 = Product(
    product_id=101,
    category_id=CATEGORY_10.category_id,
    product_name="USB-кабель",
    list_price=Decimal("500.00"),
)

EVENT_001 = Event(
    event_id="evt_001",
    user_id=USER_42.user_id,
    event_timestamp=datetime(2025, 1, 1, 23, 50, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 1, 23, 51, tzinfo=UTC),
    event_type="view_product",
    product_id=PRODUCT_101.product_id,
    price=PRODUCT_101.list_price,
    device_type="mobile",
    traffic_source="organic"
)

EVENT_002 = replace(
    EVENT_001,
    event_id="evt_002",
    event_timestamp=datetime(2025, 1, 2, 0, 5, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 2, 0, 6, tzinfo=UTC),
    event_type="add_to_cart",
    quantity=2,
)

EVENT_003 = replace(
    EVENT_002,
    event_id="evt_003",
    event_timestamp=datetime(2025, 1, 2, 0, 10, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 2, 0, 11, tzinfo=UTC),
    event_type="checkout",
)

EVENT_004 = replace(
    EVENT_003,
    event_id="evt_004",
    event_timestamp=datetime(2025, 1, 2, 0, 15, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 2, 0, 16, tzinfo=UTC),
    event_type="purchase",
    order_id="ORD-001",
)

EVENT_005 = Event(
    event_id="evt_005",
    user_id=USER_43.user_id,
    event_timestamp=datetime(2025, 1, 2, 10, 0, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 2, 10, 1, tzinfo=UTC),
    event_type="view_product",
    product_id=PRODUCT_101.product_id,
    price=PRODUCT_101.list_price,
    device_type="desktop",
    traffic_source="ads",
)

EVENT_006 = replace(
    EVENT_005,
    event_id="evt_006",
    event_timestamp=datetime(2025, 1, 2, 10, 5, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 2, 10, 6, tzinfo=UTC),
    event_type="add_to_cart",
    quantity=1,
)

EVENT_004_RETRY = replace(
    EVENT_004,
    ingested_at=datetime(2025, 1, 2, 10, 7, tzinfo=UTC),
)

EVENT_007 = replace(
    EVENT_005,
    event_id="evt_007",
    event_timestamp=datetime(2025, 1, 2, 10, 10, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 2, 10, 11, tzinfo=UTC),
    product_id=999,
    price=Decimal("700.00"),
)

EVENT_008 = Event(
    event_id="evt_008",
    user_id=USER_42.user_id,
    event_timestamp=datetime(2025, 1, 1, 23, 35, tzinfo=UTC),
    ingested_at=datetime(2025, 1, 2, 10, 20, tzinfo=UTC),
    event_type="search",
    device_type="mobile",
    traffic_source="organic",
)

USERS: tuple[User, ...] = (USER_42, USER_43)

CATEGORIES: tuple[Category, ...] = (CATEGORY_10,)

PRODUCTS: tuple[Product, ...] = (PRODUCT_101,)

EVENTS: tuple[Event, ...] = (
    EVENT_001,
    EVENT_002,
    EVENT_003,
    EVENT_004,
    EVENT_005,
    EVENT_006,
    EVENT_004_RETRY,
    EVENT_007,
    EVENT_008,
)
