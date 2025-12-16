from django.contrib import admin
from .models import SiteSettings, NavbarItem, Product

admin.site.register(SiteSettings)
admin.site.register(NavbarItem)
admin.site.register(Product)
from .models import SiteSettings, NavbarItem, Product, Banner
admin.site.register(Banner)

from django.contrib import admin
from .models import SiteSettings, NavbarItem, Product, Banner, Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    inlines = [OrderItemInline]

admin.site.register(OrderItem)

