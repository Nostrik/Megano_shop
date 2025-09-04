from rest_framework import serializers
from .models import Basket
from catalog.serializers import ProductSerializer


class BasketSerializer(serializers.ModelSerializer):
    product = ProductSerializer()

    class Meta:
        model = Basket
        fields = [
            'id', 'product', 'quantity', 'added_at',
        ]


class BasketCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Basket
        fields = ['product', 'quantity']
