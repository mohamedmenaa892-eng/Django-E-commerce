from django.db import models
from django.conf import settings
import uuid
from django.utils.text import slugify
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    
    def __str__(self):
        return self.name

# CREATE MODEL PRODUCT
class Product(models.Model):
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name='products') 
    name = models.CharField(max_length=200) 
    slug = models.SlugField(unique=True,blank=True,null=True) 
    description = models.TextField(blank=True,null=True) 
    price = models.DecimalField(max_digits=10,decimal_places=2) 
    quantity = models.PositiveBigIntegerField() 
    create_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-create_at']
    
    def __str__(self):
        return self.name
    
    def save(self,*args,**kwargs):
        if self.slug is None:
            self.slug = f'{slugify(self.name)}-{uuid.uuid4().hex[:7]}'
        return super().save(*args,**kwargs)
    
    def get_absolute_url(self):
        kwargs = {
            'slug':self.slug
        }
        return reverse('detail_product',kwargs=kwargs)


class ProductImage(models.Model):
    product = models.ForeignKey(Product,on_delete=models.CASCADE,related_name='images')
    image = models.ImageField(upload_to='product/')
    is_main = models.BooleanField(default=False)