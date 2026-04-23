from django.urls import path 
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('category/<slug:slug>',views.category,name='category'),
    path('detail_product/<slug:slug>',views.detail_product,name='detail_product'),
    path('search/',views.search,name='search'),
]