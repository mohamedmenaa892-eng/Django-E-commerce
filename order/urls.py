from django.urls import path 
from . import views


urlpatterns = [
    path('chekout/',views.checkout,name='chekout'),
]