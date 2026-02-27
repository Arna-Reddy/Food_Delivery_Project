from django.contrib import admin
from .models import *

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'status', 'created_at')
    list_filter = ('status',)

admin.site.register(Order, OrderAdmin)
admin.site.register(Category)
admin.site.register(Restaurant)
admin.site.register(FoodItem)
admin.site.register(OrderItem)