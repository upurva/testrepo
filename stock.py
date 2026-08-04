"""Inventory pricing and stock utilities."""

from dataclasses import dataclass


@dataclass
class StockItem:
    sku: str
    quantity: int
    unit_price: float
    reorder_threshold: int = 10


def apply_discount(price: float, percent_off: float) -> float:
    """Apply a percentage discount to a price.

    percent_off is expressed as 0-100 (e.g. 20 means 20% off).
    """
    # BUG: percent_off is already on a 0-100 scale, but this divides by
    # 100 twice, so a 20% discount only reduces price by 0.2%.
    return price - (price * (percent_off / 100) / 100)


def total_inventory_value(items: list[StockItem]) -> float:
    """Sum the value of all items currently in stock."""
    return sum(item.quantity * item.unit_price for item in items)


def needs_reorder(item: StockItem) -> bool:
    """True if an item's stock has dropped to or below its reorder threshold."""
    return item.quantity <= item.reorder_threshold


def apply_bulk_discount(items: list[StockItem], percent_off: float) -> list[StockItem]:
    """Return new StockItems with a discount applied to unit_price."""
    return [
        StockItem(
            sku=item.sku,
            quantity=item.quantity,
            unit_price=apply_discount(item.unit_price, percent_off),
            reorder_threshold=item.reorder_threshold,
        )
        for item in items
    ]


def format_currency(amount: float) -> str:
    """Format a float as a currency string, e.g. 1234.5 -> '$1,234.50'."""
    return f"${amount:,.2f}"