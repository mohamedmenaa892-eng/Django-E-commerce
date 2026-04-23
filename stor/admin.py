from django.contrib import admin
from . import models

@admin.register(models.Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','slug')
    search_fields = ('name',)

class ProductImageAdmin(admin.TabularInline):
    model = models.ProductImage
    extra = 6

@admin.register(models.Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('category','name','slug','description','price','quantity','create_at')
    exclude = ('slug',)
    search_fields = ('category','name')
    inlines = [ProductImageAdmin]
