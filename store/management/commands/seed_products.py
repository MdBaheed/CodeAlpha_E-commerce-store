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
    'android-performance-smartphone',
    'slim-14-inch-work-laptop',
    'marvels-spider-man-2-ps5',
    'god-of-war-ragnarok-ps5',
    'dualsense-wireless-controller',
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
        'static_image': 'store/images/products/ps5-console-product.jpg',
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
        'static_image': 'store/images/products/ps5-console-product.jpg',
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
    {
        'name': 'Premium Basmati Rice - 5 kg',
        'slug': 'premium-basmati-rice-5kg',
        'category': 'Groceries',
        'description': 'Aged long-grain basmati rice with a fragrant aroma and fluffy texture. 5 kg retail pack.',
        'price': Decimal('699.00'),
        'stock': 35,
        'static_image': 'store/images/products/rice-bag.jpg',
    },
    {
        'name': 'Pure Himalayan Honey - 500 g',
        'slug': 'pure-himalayan-honey-500g',
        'category': 'Groceries',
        'description': 'Naturally sourced honey in a 500 g sealed jar. No added flavour or preservatives.',
        'price': Decimal('449.00'),
        'stock': 28,
        'static_image': 'store/images/products/honey-product.jpg',
    },
    {
        'name': 'Family Grocery Essentials Basket',
        'slug': 'family-grocery-essentials-basket',
        'category': 'Groceries',
        'description': 'A weekly pantry bundle with pulses, grains, cooking staples and snacks.',
        'price': Decimal('1299.00'),
        'stock': 18,
        'static_image': 'store/images/products/grocery-basket.jpg',
    },
    {
        'name': 'Classic Salted Potato Chips - 200 g',
        'slug': 'classic-salted-potato-chips-200g',
        'category': 'Groceries',
        'description': 'Crisp, lightly salted potato chips in a 200 g family-size pack.',
        'price': Decimal('129.00'),
        'stock': 60,
        'static_image': 'store/images/products/chips-product.jpg',
    },
    {
        'name': 'Organic Rolled Oats - 1 kg',
        'slug': 'organic-rolled-oats-1kg',
        'category': 'Groceries',
        'description': 'Whole-grain rolled oats for porridge, smoothies and overnight recipes.',
        'price': Decimal('299.00'),
        'stock': 42,
        'static_image': 'store/images/products/oats-product.jpg',
    },
    {
        'name': 'Wireless Noise-Cancelling Headphones',
        'slug': 'wireless-noise-cancelling-headphones',
        'category': 'Tech Gadgets',
        'description': 'Over-ear wireless headphones with active noise cancellation and long battery life.',
        'price': Decimal('4999.00'),
        'stock': 14,
        'static_image': 'store/images/products/headphones.jpg',
    },
    {
        'name': 'Fitness AMOLED Smartwatch',
        'slug': 'fitness-amoled-smartwatch',
        'category': 'Tech Gadgets',
        'description': 'AMOLED fitness watch with activity tracking, notifications and 7-day typical battery life.',
        'price': Decimal('3499.00'),
        'stock': 22,
        'static_image': 'store/images/products/smartwatch.jpg',
    },
    {
        'name': 'Portable Bluetooth Speaker',
        'slug': 'portable-bluetooth-speaker',
        'category': 'Tech Gadgets',
        'description': 'Compact water-resistant Bluetooth speaker with punchy sound and rechargeable battery.',
        'price': Decimal('2499.00'),
        'stock': 25,
        'static_image': 'store/images/products/speaker.jpg',
    },
    {
        'name': 'Android Performance Smartphone',
        'slug': 'android-performance-smartphone',
        'category': 'Tech Gadgets',
        'description': 'Balanced 5G smartphone with AMOLED display, 50MP camera and fast charging.',
        'price': Decimal('21999.00'),
        'stock': 10,
        'static_image': 'store/images/products/phone.jpg',
    },
    {
        'name': 'Slim 14-inch Work Laptop',
        'slug': 'slim-14-inch-work-laptop',
        'category': 'Tech Gadgets',
        'description': 'Portable 14-inch laptop for office work, study, meetings and everyday browsing.',
        'price': Decimal('45990.00'),
        'stock': 7,
        'static_image': 'store/images/products/laptop.jpg',
    },
    {
        'name': 'Digital 1.8L Kettle',
        'slug': 'digital-1-8l-kettle',
        'category': 'Home Appliances',
        'description': 'Fast-boil 1.8 litre kettle with concealed heating plate and automatic shut-off.',
        'price': Decimal('1899.00'),
        'stock': 20,
        'static_image': 'store/images/products/kettle-product.jpg',
    },
    {
        'name': 'High-Speed Blender 750W',
        'slug': 'high-speed-blender-750w',
        'category': 'Home Appliances',
        'description': '750W countertop blender for smoothies, sauces and crushing ice.',
        'price': Decimal('3999.00'),
        'stock': 13,
        'static_image': 'store/images/products/blender-product.jpg',
    },
    {
        'name': 'Front-Load Washing Machine',
        'slug': 'front-load-washing-machine',
        'category': 'Home Appliances',
        'description': 'Efficient front-loading washer with multiple wash programmes and quick wash mode.',
        'price': Decimal('28990.00'),
        'stock': 5,
        'static_image': 'store/images/products/washer-product.jpg',
    },
    {
        'name': 'Convection Cooking Microwave',
        'slug': 'convection-cooking-microwave',
        'category': 'Home Appliances',
        'description': 'Convection microwave for reheating, baking and everyday countertop cooking.',
        'price': Decimal('10990.00'),
        'stock': 8,
        'static_image': 'store/images/products/microwave-product.jpg',
    },
    {
        'name': 'Double-Door Refrigerator',
        'slug': 'double-door-refrigerator',
        'category': 'Home Appliances',
        'description': 'Spacious frost-free double-door refrigerator for family kitchens.',
        'price': Decimal('34990.00'),
        'stock': 4,
        'static_image': 'store/images/products/fridge-product.jpg',
    },
    {
        'name': 'Dragon Ball Xenoverse 2 - PS5',
        'slug': 'dragon-ball-xenoverse-2-ps5',
        'category': 'PS5 Games',
        'description': 'Experience Dragon Ball battles in a huge story campaign with iconic characters and custom fighters.',
        'specifications': 'Platform: PlayStation 5\nGameplay: Single-player / Online multiplayer\nGenre: Fighting / Action RPG\nMode: Controller support',
        'price': Decimal('3999.00'),
        'stock': 18,
        'static_image': 'store/images/products/dragon-ball-xenoverse-2.jpg',
    },
    {
        'name': 'Fortnite - PS5',
        'slug': 'fortnite-ps5',
        'category': 'PS5 Games',
        'description': 'Drop into the island, build, battle and play the latest Fortnite action with friends.',
        'specifications': 'Platform: PlayStation 5\nGameplay: Online multiplayer\nGenre: Battle royale / Survival\nMode: Solo / Team',
        'price': Decimal('3499.00'),
        'stock': 15,
        'static_image': 'store/images/products/fortnite-battle-royale.webp',
    },
    {
        'name': 'EA Sports FC 26 - PS5',
        'slug': 'ea-sports-fc-26-ps5',
        'category': 'PS5 Games',
        'description': 'Modern football simulation with updated teams, clubs and gameplay modes.',
        'specifications': 'Platform: PlayStation 5\nGameplay: Single-player / Online multiplayer\nGenre: Sports / Football\nModes: Career / Ultimate Team',
        'price': Decimal('4299.00'),
        'stock': 12,
        'static_image': 'store/images/products/ea-sports-fc-26-cover.webp',
    },
    {
        'name': 'Red PS5 DualSense Wireless Controller',
        'slug': 'red-dualsense-wireless-controller',
        'category': 'Controllers',
        'description': 'Red PS5 wireless controller with haptic feedback, adaptive triggers and motion controls.',
        'specifications': 'Compatibility: PlayStation 5\nConnection: Wireless Bluetooth / USB-C\nFeatures: Haptic feedback, adaptive triggers\nDesign: Red finish',
        'price': Decimal('5999.00'),
        'stock': 20,
        'static_image': 'store/images/products/red-dualsense-controller.jpg',
    },
    {
        'name': 'White PS5 DualSense Wireless Controller',
        'slug': 'white-dualsense-wireless-controller',
        'category': 'Controllers',
        'description': 'White PS5 wireless controller with precision controls and immersive haptic feedback.',
        'specifications': 'Compatibility: PlayStation 5\nConnection: Wireless Bluetooth / USB-C\nFeatures: Haptic feedback, adaptive triggers\nDesign: White finish',
        'price': Decimal('5999.00'),
        'stock': 18,
        'static_image': 'store/images/products/white-dualsense-controller.jpg',
    },
    {
        'name': 'Grand Theft Auto V - PS5',
        'slug': 'grand-theft-auto-v-ps5',
        'category': 'PS5 Games',
        'description': 'The PS5 edition of the open-world action adventure with enhanced visuals.',
        'specifications': 'Platform: PlayStation 5\nGameplay: Single-player / Online multiplayer\nGenre: Open-world action / Adventure\nFeatures: Enhanced graphics and 3D audio',
        'price': Decimal('2499.00'),
        'stock': 16,
        'static_image': 'store/images/products/gta-v-cover.jpg',
    },
    {
        'name': 'Adjustable Dumbbell Set - 20 kg',
        'slug': 'adjustable-dumbbell-set-20kg',
        'category': 'Gym Gadgets',
        'description': 'Space-saving adjustable dumbbells with quick plate changes for home strength workouts.',
        'price': Decimal('5499.00'),
        'stock': 14,
        'static_image': 'store/images/products/dumbbells-product.jpg',
    },
    {
        'name': 'Cast Iron Kettlebell - 12 kg',
        'slug': 'cast-iron-kettlebell-12kg',
        'category': 'Gym Gadgets',
        'description': 'Textured cast-iron kettlebell for swings, presses, squats and functional training.',
        'price': Decimal('1799.00'),
        'stock': 24,
        'static_image': 'store/images/products/kettlebell-product.jpg',
    },
    {
        'name': 'Foldable Motorised Treadmill',
        'slug': 'foldable-motorised-treadmill',
        'category': 'Gym Gadgets',
        'description': 'Compact foldable treadmill with incline options and a built-in workout display.',
        'price': Decimal('24990.00'),
        'stock': 6,
        'static_image': 'store/images/products/treadmill-real.jpg',
    },
    {
        'name': 'Premium Yoga & Exercise Mat',
        'slug': 'premium-yoga-exercise-mat',
        'category': 'Gym Gadgets',
        'description': 'Non-slip 6 mm exercise mat with supportive cushioning for yoga and floor training.',
        'price': Decimal('1299.00'),
        'stock': 30,
        'static_image': 'store/images/products/yoga-mat-product.jpg',
    },
    {
        'name': 'Digital Jump Rope',
        'slug': 'digital-jump-rope',
        'category': 'Gym Gadgets',
        'description': 'Adjustable jump rope with a counter display for tracking jumps and workout time.',
        'price': Decimal('799.00'),
        'stock': 38,
        'static_image': 'store/images/products/jump-rope-product.jpg',
    },
]


class Command(BaseCommand):
    help = 'Seed the expanded Gadget Grove catalog with realistic INR pricing.'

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
                    'specifications': item.get('specifications', ''),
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
