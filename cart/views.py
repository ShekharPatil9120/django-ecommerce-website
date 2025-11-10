from django.shortcuts import render, redirect, get_object_or_404
from products.models import Product

# 🛒 View cart items
def view_cart(request):
    cart = request.session.get('cart', {})
    items = []
    total = 0

    for product_id, quantity in cart.items():
        product = get_object_or_404(Product, pk=product_id)
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})

    return render(request, 'cart/cart.html', {'items': items, 'total': total})


# ➕ Add to cart
def add_to_cart(request, pk):
    cart = request.session.get('cart', {})
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session['cart'] = cart
    return redirect('view_cart')


# ➖ Remove from cart
def remove_from_cart(request, pk):
    cart = request.session.get('cart', {})
    if str(pk) in cart:
        del cart[str(pk)]
        request.session['cart'] = cart
    return redirect('view_cart')


# 🧹 Clear all items from cart (optional)
def clear_cart(request):
    request.session['cart'] = {}
    return redirect('view_cart')
