from django.urls import path

from . import views

app_name = 'store'

urlpatterns = [
    path('', views.home, name='home'),
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
    path('cart/', views.cart_detail, name='cart_detail'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/update/<int:product_id>/', views.update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('orders/', views.order_history, name='order_history'),
    path(
        'orders/<int:order_id>/confirmation/',
        views.order_confirmation,
        name='order_confirmation',
    ),
    path('account/register/', views.register_view, name='register'),
    path('account/login/', views.StoreLoginView.as_view(), name='login'),
    path('account/logout/', views.StoreLogoutView.as_view(), name='logout'),
]
