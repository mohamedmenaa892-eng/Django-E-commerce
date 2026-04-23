from django.shortcuts import render , redirect , get_object_or_404
from django.http import HttpRequest
from stor.models import Product 
from .models import Cart , CartItem
from django.db import IntegrityError
from django.db.models import Sum
from .utilis import get_user_cart
from django.http import JsonResponse




def view_cart(request:HttpRequest):
    if request.user.is_authenticated:
        cart , _ = Cart.objects.get_or_create(user=request.user)
    else: 
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart , _ = Cart.objects.get_or_create(session_key=session_key)
    cartitem = cart.cartitem_set.select_related('product').all()
    return render(request,'cart/cart.html',{'cart':cart,
                                            'cartitem':cartitem})



# CRUD THE CART =================================================================

def add_to_cart(request:HttpRequest , product_id):
    
    if request.method == 'POST':
        product = get_object_or_404(Product,id=product_id)
        cart = get_user_cart(request)
        
        try:
            cartitem , created = CartItem.objects.get_or_create(
                cart = cart ,
                product = product
            )
        except IntegrityError :
            created = False
            cartitem = CartItem.objects.get(
                cart=cart,
                product=product
            )
        if not created :
            cartitem.quantity += 1
            cartitem.save()
        
        total_quantity = cart.cartitem_set.aggregate(total=Sum('quantity'))['total'] or 0
        
    return JsonResponse({
        'cart_count':total_quantity
    })




def remove_cartitem(request:HttpRequest , cartitem_id):
    if request.method == 'POST':
        user_cart = get_user_cart(request)
        cartitem = get_object_or_404(CartItem,
                                    id=cartitem_id,
                                    cart=user_cart)
        cartitem.delete()
    
    return JsonResponse({
        'deleted' : True,
        'cart_price' : user_cart.total_price
    })



def increase_item(request:HttpRequest , cartitem_id):
    if request.method == 'POST':
        user_cart = get_user_cart(request)
        cartitem = get_object_or_404(CartItem,
                                    id=cartitem_id,
                                    cart=user_cart)
        if cartitem.quantity < cartitem.product.quantity :
            cartitem.quantity += 1
            cartitem.save()
    return JsonResponse({
        'cartitem_quantity':cartitem.quantity,
        'cartitem_price':cartitem.total_price,
        'cart_price':user_cart.total_price
    })


def decrease_item(request:HttpRequest , cartitem_id):
    if request.method == 'POST':
        user_cart = get_user_cart(request)
        cartitem = get_object_or_404(CartItem,
                                    id=cartitem_id,
                                    cart=user_cart)
        if cartitem.quantity > 1 :
            cartitem.quantity -= 1
            cartitem.save()
    
    return JsonResponse({
        'cartitem_quantity':cartitem.quantity,
        'cartitem_price':cartitem.total_price,
        'cart_price':user_cart.total_price
    
    })

# =========================================================================================