from decimal import Decimal

from .models import Product

CART_SESSION_KEY = 'cart'


def get_raw_cart(session) -> dict[str, int]:
    """Return a sanitized mapping of str(product_id) -> positive int quantity."""
    raw = session.get(CART_SESSION_KEY, {})
    if not isinstance(raw, dict):
        return {}
    cleaned = {}
    for key, value in raw.items():
        try:
            pid = str(int(key))
            qty = int(value)
        except (TypeError, ValueError):
            continue
        if qty > 0:
            cleaned[pid] = qty
    return cleaned


def save_raw_cart(session, cart: dict[str, int]) -> None:
    """Persist the cart mapping to the Django session."""
    session[CART_SESSION_KEY] = cart
    session.modified = True


def build_cart_summary(session) -> dict:
    """Build server-verified cart items and totals from the database."""
    raw_cart = get_raw_cart(session)
    if not raw_cart:
        return {
            'items': [],
            'total_quantity': 0,
            'total_amount': Decimal('0.00'),
            'has_stock_issues': False,
        }

    product_ids = [int(pid) for pid in raw_cart.keys()]
    products_by_id = {
        str(p.pk): p
        for p in Product.objects.filter(pk__in=product_ids, is_active=True)
    }

    items = []
    total_quantity = 0
    total_amount = Decimal('0.00')
    has_stock_issues = False
    stale_keys = []

    for pid, qty in raw_cart.items():
        product = products_by_id.get(pid)
        if product is None:
            stale_keys.append(pid)
            continue

        stock_issue = qty > product.stock or product.stock == 0
        if stock_issue:
            has_stock_issues = True

        subtotal = product.price * qty
        total_quantity += qty
        total_amount += subtotal
        items.append(
            {
                'product': product,
                'quantity': qty,
                'unit_price': product.price,
                'subtotal': subtotal,
                'stock_issue': stock_issue,
            }
        )

    if stale_keys:
        updated_cart = {k: v for k, v in raw_cart.items() if k not in stale_keys}
        save_raw_cart(session, updated_cart)

    return {
        'items': items,
        'total_quantity': total_quantity,
        'total_amount': total_amount,
        'has_stock_issues': has_stock_issues,
    }
