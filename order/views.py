from django.shortcuts import render , redirect
from django.http import HttpRequest
from .models import Order , OrderItem
from cart.models import Cart , CartItem
from django.db.models import F , Sum
from django.db import transaction
from .form import OrederForm
from django.urls import reverse
from django.contrib import messages


@transaction.atomic
def checkout(request:HttpRequest):
    
    if not request.user.is_authenticated:
        messages.error(request,'You need to log in to complete your order confirmation')
        return redirect(f"{reverse('user_auth:login')}?next={request.get_full_path()}")
    
    # Converting the cart from a session-based cart to a user account-based cart
    session_id = request.session.session_key
    exsist_session = Cart.objects.filter(session_key=session_id,user=None).first()
    user_cart , created = Cart.objects.get_or_create(user=request.user)
    if exsist_session :
        for item in exsist_session.cartitem_set().all():
            user , created = CartItem.objects.get_or_create(
                cart = user_cart,
                product = item.product
            )
            if not created:
                user.quantity += item.quantity
            else:
                user.quantity = item.quantity
            user.save()
            exsist_session.delete()
    
    cart = user_cart
    
    # Convert the cart into an order
    cartitem = cart.cartitem_set.select_related('product').all()
    form = OrederForm(request.POST or None)
    
    if not cartitem.exists():
        return redirect('home')
    
    
    if request.method == 'POST':
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()
        for item in cartitem :
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
                )
            
            product = item.product
            product.quantity = F('quantity') - item.quantity
            product.save()
            cartitem.delete()
        
        
        total = order.orderitem_set.aggregate(total=Sum( F('price') * F('quantity')))['total'] or 0
        order.total_price = total
        order.save()
        messages.success(request,'''
                        You order has been registered. We will contact you
                        via phone number if there are any issues finding the
                        delivery location
                        ''')
        return redirect('home')
    
    
    return render(request,'order/confirm_order.html',{'cart':cart,
                                                    'cartitem':cartitem,
                                                    'form':form
                                                    })