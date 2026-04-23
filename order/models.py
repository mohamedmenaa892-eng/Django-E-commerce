from django.db import models
from django.conf import settings
from stor.models import Product


# CREATE MODEL ORDER
class Order(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True,blank=True)
    session_key = models.CharField(max_length=30,null=True,blank=True)
    total_price = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    full_name = models.CharField(max_length=25)
    city = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)
    status_choices = (
        ('Pending','Pending'),
        ('Shipped','Shipped'),
        ('Delivered','Delivered'),
    )
    status = models.CharField(max_length=20,choices=status_choices,default='Pending')
    
    class Meta:
        ordering = ['-create_at']
    
    def __str__(self):
        return self.user


# CREATE MODEL ORDERITEM
class OrderItem(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE)
    product = models.ForeignKey(Product,on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    quantity = models.PositiveIntegerField()
    create_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-create_at']