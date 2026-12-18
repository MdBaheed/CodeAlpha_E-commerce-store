from decimal import Decimal

from django.conf import settings
from django.core.validators import FileExtensionValidator, MinValueValidator
from django.db import models
from django.templatetags.static import static
from django.utils.text import slugify


class Product(models.Model):
    """Represents a product listed in the store catalog."""

    name = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    category = models.CharField(max_length=60, default='General')
    description = models.TextField()
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
    )
    stock = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    specifications = models.TextField(
        blank=True,
        help_text='One product specification per line.',
    )
    image = models.FileField(
        upload_to='products/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(['png', 'jpg', 'jpeg', 'webp', 'avif', 'svg'])],
    )
    static_image = models.CharField(
        max_length=255,
        blank=True,
        help_text='Optional path under static/, e.g. store/images/headphones.svg',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name) or 'product'
            candidate = base_slug
            counter = 2
            while Product.objects.filter(slug=candidate).exclude(pk=self.pk).exists():
                candidate = f'{base_slug}-{counter}'
                counter += 1
            self.slug = candidate
        super().save(*args, **kwargs)

    @property
    def is_in_stock(self) -> bool:
        return self.is_active and self.stock > 0

    @property
    def stock_status_label(self) -> str:
        if not self.is_active:
            return 'Unavailable'
        if self.stock == 0:
            return 'Out of Stock'
        if self.stock <= 5:
            return f'Low Stock ({self.stock} left)'
        return f'In Stock ({self.stock} available)'

    @property
    def specification_rows(self):
        rows = []
        for line in self.specifications.splitlines():
            if ':' in line:
                label, value = line.split(':', 1)
                rows.append((label.strip(), value.strip()))
        return rows

    @property
    def display_image_url(self) -> str:
        if self.image:
            return self.image.url
        if self.static_image:
            return static(self.static_image)
        return static('store/images/placeholder.svg')

    def __str__(self) -> str:
        return self.name


class Order(models.Model):
    """Represents a customer order placed through checkout."""

    STATUS_PLACED = 'placed'
    STATUS_PROCESSING = 'processing'
    STATUS_SHIPPED = 'shipped'
    STATUS_CANCELLED = 'cancelled'

    STATUS_CHOICES = [
        (STATUS_PLACED, 'Placed'),
        (STATUS_PROCESSING, 'Processing'),
        (STATUS_SHIPPED, 'Shipped'),
        (STATUS_CANCELLED, 'Cancelled'),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='orders',
    )
    full_name = models.CharField(max_length=120)
    door_address = models.CharField(max_length=120, default='')
    street = models.CharField(max_length=180, default='')
    shipping_address = models.CharField(max_length=255, blank=True, default='')
    city = models.CharField(max_length=100)
    district = models.CharField(max_length=100, default='')
    state = models.CharField(max_length=100, default='')
    postal_code = models.CharField(max_length=20)
    order_note = models.CharField(max_length=255, blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PLACED,
    )
    total_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00'),
    )
    is_demo_order = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def formatted_address(self) -> str:
        parts = [
            self.door_address or self.shipping_address,
            self.street if self.door_address else '',
            self.city,
            self.district,
            self.state,
        ]
        cleaned = ', '.join(part for part in parts if part)
        if self.postal_code:
            return f'{cleaned} - {self.postal_code}' if cleaned else self.postal_code
        return cleaned

    def __str__(self) -> str:
        return f'Order #{self.pk} by {self.user.username}'


class OrderItem(models.Model):
    """Stores a single line item snapshot within an Order."""

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name='items',
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name='order_items',
    )
    product_name = models.CharField(max_length=150)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    @property
    def subtotal(self) -> Decimal:
        return self.unit_price * self.quantity

    def __str__(self) -> str:
        return f'{self.quantity}x {self.product_name} (Order #{self.order_id})'
