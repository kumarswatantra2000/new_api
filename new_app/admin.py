from django.contrib import admin

from .models import *
# Register your models here.
admin.site.register(Items)
admin.site.register(order)
admin.site.register(Customer)
admin.site.register(Supplier)
admin.site.register(Category)
admin.site.register(Inventory)
admin.site.register(Shipment)
admin.site.register(Payment)
admin.site.register(Review)
admin.site.register(Discount)
admin.site.register(Wishlist)
admin.site.register(Subscription)
admin.site.register(Notification)
# admin.site.register(Return)
admin.site.register(Cart)