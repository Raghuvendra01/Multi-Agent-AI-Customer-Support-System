from django.contrib import admin

from .models import Order,Product,RefundRequest

class OrderAdmin(admin.ModelAdmin):
     list_display = ['user', 'product_name', 'amount', 'status', 'carrier', 'tracking_number']

class ProductAdmin(admin.ModelAdmin):
     list_display = ['name', 'price', 'category', 'in_stock']

class RefundRequestAdmin(admin.ModelAdmin):
    list_display = ['order', 'user', 'reason', 'status', 'created_at']

admin.site.register(Order,OrderAdmin)
admin.site.register(Product,ProductAdmin)
admin.site.register(RefundRequest,RefundRequestAdmin)
