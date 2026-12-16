from django.contrib import admin
from django.utils.html import format_html

from .models import Order, OrderItem, Product

admin.site.site_header = 'Gadget Grove Control Center'
admin.site.site_title = 'Gadget Grove Admin'
admin.site.index_title = 'Storefront Catalog & Order Hub'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'category',
        'price',
        'stock',
        'stock_badge',
        'is_active',
        'updated_at',
    )
    list_filter = ('is_active', 'category')
    search_fields = ('name', 'description', 'category')
    list_editable = ('price', 'stock', 'is_active')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at')

    @admin.display(description='Availability')
    def stock_badge(self, obj):
        if not obj.is_active:
            return format_html('<span class="vm-badge vm-badge-muted">Hidden</span>')
        if obj.stock == 0:
            return format_html('<span class="vm-badge vm-badge-danger">Out of Stock</span>')
        if obj.stock <= 5:
            return format_html('<span class="vm-badge vm-badge-warn">Low ({})</span>', obj.stock)
        return format_html('<span class="vm-badge vm-badge-ok">In Stock ({})</span>', obj.stock)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    can_delete = False
    readonly_fields = ('product', 'product_name', 'unit_price', 'quantity', 'line_subtotal')

    @admin.display(description='Subtotal')
    def line_subtotal(self, obj):
        return f'₹{obj.subtotal:,.2f}'


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'user',
        'full_name',
        'city',
        'district',
        'state',
        'status',
        'status_badge',
        'total_amount',
        'created_at',
    )
    list_filter = ('status', 'state', 'created_at')
    list_editable = ('status',)
    search_fields = (
        'id',
        'user__username',
        'full_name',
        'door_address',
        'street',
        'city',
        'district',
        'state',
        'postal_code',
    )
    readonly_fields = ('user', 'total_amount', 'created_at')
    exclude = ('is_demo_order',)
    inlines = [OrderItemInline]

    @admin.display(description='Status Badge')
    def status_badge(self, obj):
        css_map = {
            Order.STATUS_PLACED: 'vm-badge-info',
            Order.STATUS_PROCESSING: 'vm-badge-warn',
            Order.STATUS_SHIPPED: 'vm-badge-ok',
            Order.STATUS_CANCELLED: 'vm-badge-danger',
        }
        badge_cls = css_map.get(obj.status, 'vm-badge-muted')
        return format_html(
            '<span class="vm-badge {}">{}</span>',
            badge_cls,
            obj.get_status_display(),
        )
