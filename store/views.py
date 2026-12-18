from decimal import Decimal

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .cart import build_cart_summary, get_raw_cart, save_raw_cart
from .forms import (
    AddToCartForm,
    CheckoutForm,
    RegistrationForm,
    StyledAuthenticationForm,
    UpdateCartQuantityForm,
)
from .models import Order, OrderItem, Product


def _safe_redirect_target(request, fallback='store:home'):
    next_url = request.POST.get('next') or request.GET.get('next')
    if next_url and url_has_allowed_host_and_scheme(
        url=next_url,
        allowed_hosts={request.get_host()},
        require_https=request.is_secure(),
    ):
        return next_url
    return fallback


def home(request):
    """Display active products with optional search, category, stock, and sort filters."""
    products = Product.objects.filter(is_active=True)

    search_query = request.GET.get('q', '').strip()
    selected_category = request.GET.get('category', '').strip()
    in_stock_only = request.GET.get('in_stock') == '1'
    sort_by = request.GET.get('sort', 'featured').strip()

    if search_query:
        products = products.filter(
            Q(name__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(category__icontains=search_query)
        )

    if selected_category:
        products = products.filter(category__iexact=selected_category)

    if in_stock_only:
        products = products.filter(stock__gt=0)

    sort_map = {
        'price_asc': ('price', 'name'),
        'price_desc': ('-price', 'name'),
        'newest': ('-created_at', 'name'),
        'featured': ('category', 'price', 'name'),
    }
    products = products.order_by(*sort_map.get(sort_by, sort_map['featured']))

    categories = (
        Product.objects.filter(is_active=True)
        .values_list('category', flat=True)
        .distinct()
        .order_by('category')
    )

    featured_category_names = [
        'Groceries',
        'Tech Gadgets',
        'Home Appliances',
        'PS5 Games',
        'Controllers',
        'Gym Gadgets',
    ]
    category_sections = [
        {
            'name': category_name,
            'products': Product.objects.filter(
                is_active=True,
                category__iexact=category_name,
            ).order_by('price')[:4],
        }
        for category_name in featured_category_names
        if Product.objects.filter(is_active=True, category__iexact=category_name).exists()
    ]

    return render(
        request,
        'store/home.html',
        {
            'products': products,
            'categories': categories,
            'category_sections': category_sections,
            'search_query': search_query,
            'selected_category': selected_category,
            'in_stock_only': in_stock_only,
            'sort_by': sort_by,
        },
    )


def product_detail(request, slug):
    """Display details, stock status, and add-to-cart form for a single product."""
    product = get_object_or_404(Product, slug=slug, is_active=True)
    related_products = (
        Product.objects.filter(is_active=True, category=product.category)
        .exclude(pk=product.pk)[:3]
    )
    raw_cart = get_raw_cart(request.session)
    in_cart_qty = raw_cart.get(str(product.pk), 0)

    return render(
        request,
        'store/product_detail.html',
        {
            'product': product,
            'form': AddToCartForm(initial={'quantity': 1}),
            'in_cart_qty': in_cart_qty,
            'related_products': related_products,
        },
    )


def cart_detail(request):
    """Display the current session shopping cart with server-calculated totals."""
    summary = build_cart_summary(request.session)
    return render(request, 'store/cart.html', {'cart': summary})


@require_POST
def add_to_cart(request, product_id):
    """Validate product availability and stock before adding items to session cart."""
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    form = AddToCartForm(request.POST)

    if not form.is_valid():
        messages.error(request, 'Please enter a valid quantity (1 to 99).')
        return redirect('store:product_detail', slug=product.slug)

    if product.stock <= 0:
        messages.error(request, f'"{product.name}" is currently out of stock.')
        return redirect(
            _safe_redirect_target(
                request,
                fallback=redirect('store:product_detail', slug=product.slug).url,
            )
        )

    requested_qty = form.cleaned_data['quantity']
    cart = get_raw_cart(request.session)
    pid = str(product.pk)
    new_qty = cart.get(pid, 0) + requested_qty

    if new_qty > product.stock:
        messages.error(
            request,
            f'Cannot add {requested_qty} more of "{product.name}". '
            f'Only {product.stock} left in stock (you already have {cart.get(pid, 0)} in your cart).',
        )
        return redirect('store:product_detail', slug=product.slug)

    cart[pid] = new_qty
    save_raw_cart(request.session, cart)
    messages.success(request, f'Added {requested_qty} x "{product.name}" to your cart.')
    return redirect(_safe_redirect_target(request, fallback='store:cart_detail'))


@require_POST
def update_cart_item(request, product_id):
    """Update item quantity or remove item from the shopping cart."""
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    form = UpdateCartQuantityForm(request.POST)

    if not form.is_valid():
        messages.error(request, 'Please enter a valid quantity.')
        return redirect('store:cart_detail')

    qty = form.cleaned_data['quantity']
    cart = get_raw_cart(request.session)
    pid = str(product.pk)

    if qty == 0:
        if pid in cart:
            del cart[pid]
            save_raw_cart(request.session, cart)
            messages.info(request, f'Removed "{product.name}" from your cart.')
        return redirect('store:cart_detail')

    if product.stock <= 0:
        cart.pop(pid, None)
        save_raw_cart(request.session, cart)
        messages.error(request, f'"{product.name}" is out of stock and was removed from your cart.')
        return redirect('store:cart_detail')

    if qty > product.stock:
        messages.error(
            request,
            f'Only {product.stock} unit(s) of "{product.name}" are available.',
        )
        return redirect('store:cart_detail')

    cart[pid] = qty
    save_raw_cart(request.session, cart)
    messages.success(request, f'Updated "{product.name}" quantity to {qty}.')
    return redirect('store:cart_detail')


@require_POST
def remove_from_cart(request, product_id):
    """Remove a specific product from the shopping cart."""
    cart = get_raw_cart(request.session)
    pid = str(product_id)
    if pid in cart:
        del cart[pid]
        save_raw_cart(request.session, cart)
        messages.info(request, 'Item removed from your cart.')
    return redirect('store:cart_detail')


@login_required
def checkout(request):
    """Validate cart, persist address in session, and create an Order + OrderItems atomically."""
    summary = build_cart_summary(request.session)
    if not summary['items']:
        messages.warning(request, 'Your cart is empty. Add a product before checking out.')
        return redirect('store:home')

    session_address = request.session.get('delivery_address', {})

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            raw_cart = get_raw_cart(request.session)
            if not raw_cart:
                messages.warning(request, 'Your cart is empty.')
                return redirect('store:home')

            cleaned = form.cleaned_data
            combined_street_address = f"{cleaned['door_address']}, {cleaned['street']}"

            # Save address details in the user's session for convenience on future checkouts
            request.session['delivery_address'] = {
                'full_name': cleaned['full_name'],
                'door_address': cleaned['door_address'],
                'street': cleaned['street'],
                'city': cleaned['city'],
                'district': cleaned['district'],
                'state': cleaned['state'],
                'postal_code': cleaned['postal_code'],
            }
            request.session.modified = True

            product_ids = [int(pid) for pid in raw_cart.keys()]
            try:
                with transaction.atomic():
                    locked_products = {
                        str(p.pk): p
                        for p in Product.objects.select_for_update().filter(pk__in=product_ids)
                    }

                    validated_lines = []
                    order_total = Decimal('0.00')

                    for pid, qty in raw_cart.items():
                        product = locked_products.get(pid)
                        if product is None or not product.is_active:
                            raise ValueError('One or more items in your cart are no longer available.')
                        if qty < 1:
                            raise ValueError('Item quantities must be at least 1.')
                        if product.stock < qty:
                            raise ValueError(
                                f'Insufficient stock for "{product.name}". '
                                f'Available: {product.stock}, requested: {qty}.'
                            )
                        line_total = product.price * qty
                        order_total += line_total
                        validated_lines.append((product, qty))

                    order = Order.objects.create(
                        user=request.user,
                        full_name=cleaned['full_name'],
                        door_address=cleaned['door_address'],
                        street=cleaned['street'],
                        shipping_address=combined_street_address,
                        city=cleaned['city'],
                        district=cleaned['district'],
                        state=cleaned['state'],
                        postal_code=cleaned['postal_code'],
                        order_note=cleaned['order_note'],
                        total_amount=order_total,
                        is_demo_order=True,
                    )

                    for product, qty in validated_lines:
                        OrderItem.objects.create(
                            order=order,
                            product=product,
                            product_name=product.name,
                            unit_price=product.price,
                            quantity=qty,
                        )
                        product.stock -= qty
                        product.save(update_fields=['stock', 'updated_at'])

                save_raw_cart(request.session, {})
                messages.success(
                    request,
                    f'Order #{order.pk} placed successfully!',
                )
                return redirect('store:order_confirmation', order_id=order.pk)

            except ValueError as exc:
                messages.error(request, str(exc))
                return redirect('store:cart_detail')
    else:
        default_name = request.user.get_full_name().strip() or request.user.username
        initial_data = {
            'full_name': session_address.get('full_name') or default_name,
            'door_address': session_address.get('door_address', ''),
            'street': session_address.get('street', ''),
            'city': session_address.get('city', ''),
            'district': session_address.get('district', ''),
            'state': session_address.get('state', ''),
            'postal_code': session_address.get('postal_code', ''),
        }
        form = CheckoutForm(initial=initial_data)

    return render(
        request,
        'store/checkout.html',
        {
            'form': form,
            'cart': summary,
            'has_saved_session_address': bool(session_address),
        },
    )


@login_required
def order_confirmation(request, order_id):
    """Show confirmation summary for a user's own placed order."""
    order = get_object_or_404(
        Order.objects.prefetch_related('items__product'),
        pk=order_id,
        user=request.user,
    )
    return render(request, 'store/order_confirmation.html', {'order': order})


@login_required
def order_history(request):
    """Show account overview and personal order history for the signed-in user."""
    orders = (
        Order.objects.filter(user=request.user)
        .prefetch_related('items__product')
        .order_by('-created_at')
    )
    return render(request, 'store/orders.html', {'orders': orders})


def register_view(request):
    """Register a new user using Django's built-in password hashing and validation."""
    if request.user.is_authenticated:
        return redirect('store:home')

    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.username}! Your account has been created.')
            return redirect(_safe_redirect_target(request, fallback='store:home'))
    else:
        form = RegistrationForm()

    return render(request, 'store/register.html', {'form': form})


class StoreLoginView(auth_views.LoginView):
    """Sign-in view with clean styling and welcome flash message."""

    template_name = 'store/login.html'
    authentication_form = StyledAuthenticationForm
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, f'Signed in as {form.get_user().username}.')
        return super().form_valid(form)


class StoreLogoutView(auth_views.LogoutView):
    """POST-only logout view with confirmation flash message."""

    def post(self, request, *args, **kwargs):
        messages.info(request, 'You have been signed out.')
        return super().post(request, *args, **kwargs)
