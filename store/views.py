from django.shortcuts import render, redirect
from .models import Product, Order

def home(request):
    q = request.GET.get('q')
    products = Product.objects.all()
    if q:
        products = products.filter(name__icontains=q)
    return render(request, 'home.html', {'products': products})


def add_to_cart(request, id):
    cart = request.session.get('cart', {})
    cart[str(id)] = cart.get(str(id), 0) + 1
    request.session['cart'] = cart
    return redirect('cart')


def cart(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    total = sum(p.price * cart[str(p.id)] for p in products)
    return render(request, 'cart.html', {'products': products, 'cart': cart, 'total': total})


def checkout(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    total = sum(p.price * cart[str(p.id)] for p in products)

    if request.method == 'POST':
        Order.objects.create(total_amount=total)
        request.session['cart'] = {}
        return redirect('home')

    return render(request, 'checkout.html', {'total': total})
