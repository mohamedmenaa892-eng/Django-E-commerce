from django.http import HttpRequest
from cart.models import Cart
from django.db.models import Sum


def cart(request:HttpRequest):
    
    if request.user.is_authenticated:
        cart,_ = Cart.objects.get_or_create(user=request.user)
        total_quantity = cart.cartitem_set.aggregate(total=Sum('quantity'))['total'] or 0
    
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart,_ = Cart.objects.get_or_create(session_key=session_key)
        total_quantity = cart.cartitem_set.aggregate(total=Sum('quantity'))['total'] or 0
    
    return {
        'cart_count':total_quantity
    }