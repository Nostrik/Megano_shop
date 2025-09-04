from rest_framework import serializers
from catalog.models import Product, ImageProduct, Tag
from .models import Order
from catalog.serializers import ImageProductSerializer, TagSerializer, ProductSerializer


class OrderSerializer(serializers.ModelSerializer):
    products = ProductSerializer(many=True)
    createdAt = serializers.DateTimeField(source='created_at', format='%Y-%m-%d %H:%M')

    class Meta:
        model = Order
        fields = [
            'id', 'createdAt', 'full_name', 'email', 'phone', 'delivery_type',
            'payment_type', 'total_cost', 'status', 'city', 'address', 'products'
        ]
