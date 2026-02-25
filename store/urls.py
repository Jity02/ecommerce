from django.urls import path
from . import views

urlpatterns = [

    # ===============================
    # HOME
    # ===============================
    path('', views.home, name='home'),

    # ===============================
    # AUTH SYSTEM
    # ===============================
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),

    # ===============================
    # PROFILE
    # ===============================
    path('profile/', views.profile, name='profile'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('my-orders/', views.my_orders, name='my_orders'),

    # ===============================
    # CART
    # ===============================
    path('add/<int:id>/', views.add_to_cart, name='add'),
    path('cart/', views.cart, name='cart'),
    path('increase/<int:id>/', views.increase_quantity, name='increase'),
    path('decrease/<int:id>/', views.decrease_quantity, name='decrease'),
    path('remove/<int:id>/', views.remove_from_cart, name='remove'),

    # ===============================
    # CHECKOUT
    # ===============================
    path('checkout/', views.checkout, name='checkout'),

    # ===============================
    # ORDERS
    # ===============================
    path('payment-success/<int:order_id>/', views.payment_success, name='payment_success'),
    path('order/<int:order_id>/', views.order_detail, name='order_detail'),

]
