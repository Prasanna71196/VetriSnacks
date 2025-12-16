from django.db import models

class SiteSettings(models.Model):
    logo = models.ImageField(upload_to='logo/')
    site_name = models.CharField(max_length=100, default='VetriSnacks')

    def __str__(self):
        return self.site_name

class NavbarItem(models.Model):
    POSITION_CHOICES = (
        ('left', 'Left'),
        ('center', 'Center'),
        ('right', 'Right'),
    )
    label = models.CharField(max_length=50)
    url = models.CharField(max_length=200, blank=True)
    position = models.CharField(max_length=10, choices=POSITION_CHOICES)
    order = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f'{self.position} - {self.label}'

class Product(models.Model):
    name = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='products/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Banner(models.Model):
    image = models.ImageField(upload_to='banners/')
    order = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"Banner {self.id} - {self.order}"

from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Order(models.Model):
    STATUS_CHOICES = (
        ('purchased', 'Purchased'),
        ('accepted', 'Accepted'),
        ('delivered', 'Delivered'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    razorpay_order_id = models.CharField(max_length=100, blank=True, null=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='purchased')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Order #{self.id} - {self.user.username}'

class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=8, decimal_places=2)  # snapshot

    def __str__(self):
        return f'{self.product.name} x {self.quantity}'
