from rest_framework import serializers


class ReviewSerializer(serializers.Serializer):
    author = serializers.CharField()
    email = serializers.EmailField()
    text = serializers.CharField()
    rate = serializers.IntegerField()
    date = serializers.CharField()


class SpecificationSerializer(serializers.Serializer):
    name = serializers.CharField()
    value = serializers.CharField()


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    category = serializers.IntegerField()
    price = serializers.FloatField()
    count = serializers.IntegerField()
    date = serializers.CharField()
    title = serializers.CharField()
    description = serializers.CharField()
    fullDescription = serializers.CharField()
    freeDelivery = serializers.BooleanField()
    images = serializers.ListField(child=serializers.CharField())
    tags = serializers.ListField(child=serializers.CharField())
    reviews = ReviewSerializer(many=True)
    specifications = SpecificationSerializer(many=True)
    rating = serializers.FloatField()
