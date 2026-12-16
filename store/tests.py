from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Order, OrderItem, Product


class StoreFlowTests(TestCase):
    def setUp(self):
        self.headphones = Product.objects.create(
            name='Test Headphones',
            category='Audio',
            description='Crisp audio for testing.',
            price=Decimal('50.00'),
            stock=3,
            is_active=True,
        )
        self.out_of_stock = Product.objects.create(
            name='Empty Stand',
            category='Workspace',
            description='Currently sold out.',
            price=Decimal('25.00'),
            stock=0,
            is_active=True,
        )
        self.user = User.objects.create_user(
            username='alice',
            password='StrongPassword123!',
        )
        self.other_user = User.objects.create_user(
            username='bob',
            password='StrongPassword123!',
        )

    def test_home_and_product_detail_render(self):
        home_resp = self.client.get(reverse('store:home'))
        self.assertEqual(home_resp.status_code, 200)
        self.assertContains(home_resp, 'Test Headphones')
        self.assertContains(home_resp, 'Out of Stock')

        detail_resp = self.client.get(
            reverse('store:product_detail', kwargs={'slug': self.headphones.slug})
        )
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, '&#8377;50.00')

    def test_cannot_add_out_of_stock_or_exceed_stock(self):
        resp_oos = self.client.post(
            reverse('store:add_to_cart', kwargs={'product_id': self.out_of_stock.id}),
            {'quantity': 1},
        )
        self.assertEqual(resp_oos.status_code, 302)
        self.assertEqual(self.client.session.get('cart', {}), {})

        resp_over = self.client.post(
            reverse('store:add_to_cart', kwargs={'product_id': self.headphones.id}),
            {'quantity': 5},
        )
        self.assertEqual(resp_over.status_code, 302)
        self.assertEqual(self.client.session.get('cart', {}), {})

    def test_checkout_requires_login_and_enforces_server_prices(self):
        self.client.post(
            reverse('store:add_to_cart', kwargs={'product_id': self.headphones.id}),
            {'quantity': 2},
        )

        anon_checkout = self.client.get(reverse('store:checkout'))
        self.assertEqual(anon_checkout.status_code, 302)
        self.assertIn(reverse('store:login'), anon_checkout.url)

        self.client.force_login(self.user)
        # Even if tampered extra POST price fields are sent, server uses DB price.
        checkout_resp = self.client.post(
            reverse('store:checkout'),
            {
                'full_name': 'Alice Tester',
                'door_address': 'Flat 204, Maple Residency',
                'street': '42 University Ave',
                'city': 'Austin',
                'district': 'Travis',
                'state': 'Texas',
                'postal_code': '78701',
                'order_note': 'Leave at front desk',
                'total_amount': '0.01',
                'unit_price': '0.01',
            },
        )
        self.assertEqual(checkout_resp.status_code, 302)

        order = Order.objects.get(user=self.user)
        self.assertEqual(order.total_amount, Decimal('100.00'))
        self.assertEqual(order.door_address, 'Flat 204, Maple Residency')
        self.assertEqual(order.street, '42 University Ave')
        self.assertEqual(order.city, 'Austin')
        self.assertEqual(order.district, 'Travis')
        self.assertEqual(order.state, 'Texas')
        self.assertEqual(
            self.client.session.get('delivery_address', {}).get('state'),
            'Texas',
        )
        item = OrderItem.objects.get(order=order)
        self.assertEqual(item.unit_price, Decimal('50.00'))
        self.assertEqual(item.quantity, 2)

        self.headphones.refresh_from_db()
        self.assertEqual(self.headphones.stock, 1)
        self.assertEqual(self.client.session.get('cart'), {})

    def test_user_cannot_view_another_users_order_confirmation(self):
        order = Order.objects.create(
            user=self.user,
            full_name='Alice Tester',
            door_address='Flat 204',
            street='42 University Ave',
            shipping_address='Flat 204, 42 University Ave',
            city='Austin',
            district='Travis',
            state='Texas',
            postal_code='78701',
            total_amount=Decimal('50.00'),
        )
        self.client.force_login(self.other_user)
        resp = self.client.get(
            reverse('store:order_confirmation', kwargs={'order_id': order.id})
        )
        self.assertEqual(resp.status_code, 404)

    def test_registration_hashes_password_and_logs_in(self):
        resp = self.client.post(
            reverse('store:register'),
            {
                'username': 'charlie',
                'email': 'charlie@example.com',
                'password1': 'ComplexPass987!',
                'password2': 'ComplexPass987!',
            },
        )
        self.assertEqual(resp.status_code, 302)
        charlie = User.objects.get(username='charlie')
        self.assertNotEqual(charlie.password, 'ComplexPass987!')
        self.assertTrue(charlie.check_password('ComplexPass987!'))
