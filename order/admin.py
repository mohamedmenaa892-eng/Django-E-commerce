from django.contrib import admin
from . import models

class OrderAdmin(admin.ModelAdmin):
    list_display = ('user','session_key','total_price','city','phone','address','status','create_at')

class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order','product','price','quantity','create_at')
    search_fields = ('product','price')

admin.site.register(models.Order,OrderAdmin)
admin.site.register(models.OrderItem,OrderItemAdmin)