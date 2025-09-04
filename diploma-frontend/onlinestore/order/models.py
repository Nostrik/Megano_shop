from django.db import models
from catalog.models import Product, ImageProduct, Tag, Image


class Order(models.Model):
    DELIVERY_CHOICES = (
        ('free', 'Free'),
        ('Paid', 'paid'),
    )

    PAYMENT_CHOICES = (
        ('online', 'Online'),
        ('cash', 'Cash'),
    )

    STATUS_CHOICES = (
        ('accepted', 'Accepted'),
        ('pending', 'Pending'),
        ('cancelled', 'Cancelled'),
    )

    created_at = models.DateTimeField(auto_now_add=True)
    full_name = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    delivery_type = models.CharField(max_length=10, choices=DELIVERY_CHOICES)
    payment_type = models.CharField(max_length=10, choices=PAYMENT_CHOICES)
    total_cost = models.FloatField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    products = models.ManyToManyField(Product)