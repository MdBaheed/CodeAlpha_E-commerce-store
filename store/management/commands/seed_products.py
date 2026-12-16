from decimal import Decimal

from django.core.management.base import BaseCommand

from store.models import OrderItem, Product

LEGACY_SLUGS = [
    'studio-wireless-headphones',
    'mechanical-desk-keyboard',
    'minimalist-smart-watch',
    'everyday-canvas-backpack',
    'insulated-ceramic-mug',
    'adjustable-aluminum-laptop-stand',
]

SAMPLE_PRODUCTS = [
    {
        'name': 'POCO X6 5G (8GB RAM, 256GB)',
        'slug': 'poco-x6-5g',
        'category': 'Smartphones',
        'description': (
            '6.67-inch 1.5K 120Hz CrystalRes AMOLED display, Snapdragon 7s Gen 2 5G '
            'processor, 64MP OIS triple camera, and 5100mAh battery with 67W TurboCharge.'
        ),
        'price': Decimal('18999.00'),
        'stock': 15,
        'static_image': 'store/images/products/poco-x6-5g.avif',
    },
    {
        'name': 'POCO X6 Pro 5G (12GB RAM, 512GB)',
        'slug': 'poco-x6-pro-5g',
        'category': 'Smartphones',
        'description': (
            'Flagship-grade Dimensity 8300-Ultra chipset, 120Hz Flow AMOLED display, '
            '64MP OIS camera, HyperOS out of the box, and 67W fast charging.'
        ),
        'price': Decimal('23999.00'),
        'stock': 11,
        'static_image': 'store/images/products/poco-x6-pro.avif',
    },
    {
        'name': 'POCO X7 5G (8GB RAM, 256GB)',
        'slug': 'poco-x7-5g',
        'category': 'Smartphones',
        'description': (
            'Curved 1.5K 120Hz AMOLED screen with Gorilla Glass Victus 2, Dimensity 7300 '
            'Ultra 5G, IP68 water resistance, and 50MP Sony IMX882 OIS camera.'
        ),
        'price': Decimal('21999.00'),
        'stock': 14,
        'static_image': 'store/images/products/poco-x7.avif',
    },
    {
        'name': 'POCO X7 Pro 5G (12GB RAM, 256GB)',
        'slug': 'poco-x7-pro-5g',
        'category': 'Smartphones',
        'description': (
            'Dimensity 8400-Ultra powerhouse, massive 6550mAh silicon-carbon battery with '
            '90W HyperCharge, IP68/IP69 durability, and 50MP OIS flagship sensor.'
        ),
        'price': Decimal('26999.00'),
        'stock': 8,
        'static_image': 'store/images/products/poco-x7-pro.avif',
    },
    {
        'name': 'POCO X8 Power 5G (12GB RAM, 256GB)',
        'slug': 'poco-x8-power-5g',
        'category': 'Smartphones',
        'description': (
            'Endurance-focused 5G smartphone featuring an ultra-high-capacity battery, '
            '120Hz AMOLED panel, vapor chamber cooling, and 100W fast charging.'
        ),
        'price': Decimal('24999.00'),
        'stock': 10,
        'static_image': 'store/images/products/poco-x8-power-5g.avif',
    },
    {
        'name': 'POCO X8 Pro Max (16GB RAM, 512GB)',
        'slug': 'poco-x8-pro-max',
        'category': 'Smartphones',
        'description': (
            'Top-tier performance flagship with 1.5K LTPO AMOLED 144Hz display, pro-grade '
            'triple OIS camera array, stereo speakers, and blazing UFS 4.0 storage.'
        ),
        'price': Decimal('32999.00'),
        'stock': 5,
        'static_image': 'store/images/products/poco-x8-pro-max.avif',
    },
    {
        'name': 'Apple iPhone 16 (Ultramarine, 128GB)',
        'slug': 'apple-iphone-16-ultramarine',
        'category': 'Smartphones',
        'description': (
            'A18 chip built for Apple Intelligence, 6.1-inch Super Retina XDR OLED, '
            'Camera Control button, 48MP Fusion camera, and MagSafe support.'
        ),
        'price': Decimal('69900.00'),
        'stock': 7,
        'static_image': 'store/images/products/iphone-16-ultramarine.png',
    },
    {
        'name': 'Apple iPhone 16e (Blush Pink, 128GB)',
        'slug': 'apple-iphone-16e-blush-pink',
        'category': 'Smartphones',
        'description': (
            'Sleek 6.1-inch OLED iPhone powered by A18 Bionic, 48MP 2-in-1 camera system, '
            'all-day battery life, Action Button, and USB-C connectivity.'
        ),
        'price': Decimal('54900.00'),
        'stock': 9,
        'static_image': 'store/images/products/iphone-16e-blush.png',
    },
    {
        'name': 'ASUS ROG Xbox Ally Handheld Console',
        'slug': 'asus-rog-xbox-ally',
        'category': 'Gaming',
        'description': (
            'Portable Windows gaming handheld with 7-inch 120Hz FHD FreeSync display, '
            'Hall-effect RGB thumbsticks, ergonomic grips, and Game Pass compatibility.'
        ),
        'price': Decimal('54990.00'),
        'stock': 6,
        'static_image': 'store/images/products/rog-xbox-ally.jpg',
    },
    {
        'name': 'Sony PlayStation 5 Slim 1TB Console',
        'slug': 'sony-ps5-slim-1tb',
        'category': 'Gaming',
        'description': (
            'Ultra-high-speed 1TB SSD, ray tracing, 4K 120Hz output, Tempest 3D AudioTech, '
            'and DualSense wireless controller with haptic feedback.'
        ),
        'price': Decimal('54990.00'),
        'stock': 5,
        'static_image': 'store/images/products/ps5-slim-console.webp',
    },
    {
        'name': 'Sony PlayStation 5 Digital Edition',
        'slug': 'sony-ps5-digital-edition',
        'category': 'Gaming',
        'description': (
            'Sleek all-digital PS5 gaming console with lightning-fast SSD load times, '
            'adaptive triggers, and DualSense controller included.'
        ),
        'price': Decimal('44990.00'),
        'stock': 8,
        'static_image': 'store/images/products/ps5-digital-edition.webp',
    },
    {
        'name': 'Sony PS5 Wolverine Limited Edition',
        'slug': 'sony-ps5-limited-edition',
        'category': 'Gaming',
        'description': (
            'Collector-edition custom yellow & obsidian PlayStation 5 console bundle with '
            'matching themed DualSense controller. Limited stock drop.'
        ),
        'price': Decimal('59990.00'),
        'stock': 0,
        'static_image': 'store/images/products/ps5-limited-edition.webp',
    },
    {
        'name': 'ASUS Vivobook 15 Intel Core Laptop',
        'slug': 'asus-vivobook-15-laptop',
        'category': 'Laptops',
        'description': (
            '15.6-inch Full HD NanoEdge display, 16GB RAM, 512GB NVMe SSD, backlit '
            'chiclet keyboard, and slim Cool Silver chassis for everyday productivity.'
        ),
        'price': Decimal('46990.00'),
        'stock': 12,
        'static_image': 'store/images/products/asus-vivobook-15.webp',
    },
    {
        'name': 'ASUS Vivobook 16 Productivity Laptop',
        'slug': 'asus-vivobook-16-laptop',
        'category': 'Laptops',
        'description': (
            'Expansive 16-inch 16:10 WUXGA display, full-size numpad, 16GB DDR4 memory, '
            '512GB PCIe 4.0 SSD, and 180-degree lay-flat hinge.'
        ),
        'price': Decimal('52990.00'),
        'stock': 9,
        'static_image': 'store/images/products/asus-vivobook-16.webp',
    },
    {
        'name': 'ASUS Zenbook Snapdragon X Copilot+ PC',
        'slug': 'asus-zenbook-snapdragon-x',
        'category': 'Laptops',
        'description': (
            'Ultra-lightweight 14-inch 3K OLED Copilot+ laptop powered by Snapdragon X '
            'with dedicated NPU, multi-day battery life, and premium Rose Gold finish.'
        ),
        'price': Decimal('89990.00'),
        'stock': 4,
        'static_image': 'store/images/products/asus-zenbook-snapdragon.webp',
    },
    {
        'name': 'ASUS ProArt Studio Creator Laptop',
        'slug': 'asus-proart-studio-laptop',
        'category': 'Laptops',
        'description': (
            'Pantone-validated OLED creator workstation built for 4K video editing, 3D '
            'rendering, and AI workflows with precision ASUS DialPad.'
        ),
        'price': Decimal('139990.00'),
        'stock': 3,
        'static_image': 'store/images/products/asus-proart-laptop.webp',
    },
    {
        'name': 'Dual-Mode RGB Mechanical Keyboard',
        'slug': 'dual-mode-rgb-keyboard',
        'category': 'Keyboards',
        'description': (
            '75% hot-swappable mechanical gaming keyboard supporting USB-C wired and '
            'multi-device Bluetooth 5.1 switching with tactile switches and volume knob.'
        ),
        'price': Decimal('2799.00'),
        'stock': 20,
        'static_image': 'store/images/products/dual-mode-rgb-keyboard.webp',
    },
    {
        'name': 'K65 Custom Red & White RGB Mechanical Keyboard',
        'slug': 'k65-red-white-mechanical-keyboard',
        'category': 'Keyboards',
        'description': (
            'Compact 65% wireless mechanical keyboard featuring custom graphic keycaps, '
            'per-key RGB lighting, gasket mount, and CNC aluminum rotary knob.'
        ),
        'price': Decimal('3499.00'),
        'stock': 16,
        'static_image': 'store/images/products/red-white-mechanical-keyboard.webp',
    },
]


class Command(BaseCommand):
    help = 'Seed Gadget Grove electronics catalog with realistic INR pricing.'

    def handle(self, *args, **options):
        for old_slug in LEGACY_SLUGS:
            old_product = Product.objects.filter(slug=old_slug).first()
            if old_product:
                if OrderItem.objects.filter(product=old_product).exists():
                    old_product.is_active = False
                    old_product.save(update_fields=['is_active'])
                else:
                    old_product.delete()

        created_count = 0
        updated_count = 0
        for item in SAMPLE_PRODUCTS:
            _, created = Product.objects.update_or_create(
                slug=item['slug'],
                defaults={
                    'name': item['name'],
                    'category': item['category'],
                    'description': item['description'],
                    'price': item['price'],
                    'stock': item['stock'],
                    'is_active': True,
                    'static_image': item['static_image'],
                },
            )
            if created:
                created_count += 1
            else:
                updated_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Gadget Grove catalog ready: {created_count} created, {updated_count} updated.'
            )
        )
