from .cart import get_raw_cart


def cart_summary(request):
    """Expose cart item count across all templates for navbar badge rendering."""
    raw_cart = get_raw_cart(request.session)
    return {
        'cart_item_count': sum(raw_cart.values()),
    }
