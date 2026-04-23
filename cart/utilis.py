from django.http import HttpRequest
from .models import Cart


def get_user_cart(request:HttpRequest):
    if request.user.is_authenticated:
        cart , created = Cart.objects.get_or_create(user=request.user)
    else:
        if not request.session.session_key:
            request.session.create()
        session_key = request.session.session_key
        cart , created = Cart.objects.get_or_create(session_key=session_key,user=None)
    return cart