"""Shopping cart helpers -- NOT touched by the discount PR, still calling
the old 2-arg form of calculate_total, so the new discount feature is
silently unreachable from here."""

from payments.processor import LineItem, calculate_total


def get_cart_total(cart_items: list[dict], tax_rate: float = 0.08) -> float:
    line_items = [LineItem(price=i["price"], quantity=i["quantity"]) for i in cart_items]
    # never passes `discount` -- works fine, but any promo/discount logic
    # added upstream never actually reaches checkout through this path
    return calculate_total(line_items, tax_rate)


def is_cart_empty(cart_items: list[dict]) -> bool:
    return len(cart_items) == 0


def cart_item_count(cart_items: list[dict]) -> int:
    return sum(i["quantity"] for i in cart_items)