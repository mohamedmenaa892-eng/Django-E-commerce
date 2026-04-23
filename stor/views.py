from django.shortcuts import render , redirect , get_object_or_404
from django.http import HttpRequest
from .models import Product , Category , ProductImage
from django.db.models import Q , Prefetch , Sum
from cart.models import Cart


def home(request:HttpRequest):
    
    products = Product.objects.prefetch_related(
                Prefetch(
                    'images',
                    queryset= ProductImage.objects.filter(is_main=True)
                        )
            )
    categories = Category.objects.all()
    
    return render(request,'stor/home.html',{'categories':categories,
                                            'products':products,
                                            })




def category(request:HttpRequest,slug):
    category = get_object_or_404(Category,slug=slug)
    products = Product.objects.filter(category=category).prefetch_related(
        Prefetch(
            'images',
            queryset = ProductImage.objects.filter(
                is_main=True,
                )
        )
    )
    categories = Category.objects.all()
    return render(request,'stor/category.html',{'categories':categories,
                                                'products':products})




def detail_product(request:HttpRequest,slug):
    product = get_object_or_404(Product,slug=slug)
    image = product.images.filter(is_main=True)
    images = product.images.filter(is_main=False)
    return render(request,'stor/detail_product.html',{'product':product,
                                                        'image':image,
                                                        'images':images})




def search(request:HttpRequest):
    categories = Category.objects.all()
    query = request.GET.get('q','')
    results = []
    if query :
        results = Product.objects.filter(
                Q(name__icontains=query) | Q(description__icontains=query)
                    ).prefetch_related(
                        Prefetch(
                            'images',
                            queryset = ProductImage.objects.filter(
                                is_main=True
                                    )
                        )
                    )
    return render(request,'stor/search_results.html',{'categories':categories,
                                                        'products':results})
