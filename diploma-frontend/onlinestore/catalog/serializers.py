from rest_framework import serializers
from .models import Image, CatalogItem, ImageProduct, Tag, Product, Category, Sale, BannerImage, Banner


class ImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Image
        fields = ['src', 'alt']


class CatalogItemSerializer(serializers.ModelSerializer):
    image = ImageSerializer()
    subcategories = serializers.SerializerMethodField()

    class Meta:
        model = CatalogItem
        fields = ['id', 'title', 'image', 'subcategories']

    def get_subcategories(self, obj):
        subcategories = obj.subcategories.all()
        return CatalogItemSerializer(subcategories, many=True, context=self.context).data


class ImageProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageProduct
        fields = ['src', 'alt']


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']


class ProductSerializer(serializers.ModelSerializer):
    images = ImageProductSerializer(source='image_product', many=True, read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    # category = serializers.PrimaryKeyRelatedField(read_only=True)
    category = serializers.PrimaryKeyRelatedField(queryset=Category.objects.all())
    class Meta:
        model = Product
        fields = [
            'id',
            'category',
            'price',
            'count',
            'date',
            'title',
            'description',
            'freeDelivery',
            'reviews',
            'rating',
            'images',
            'tags',
        ]


class CategorySerializer(serializers.ModelSerializer):
    subcategories = serializers.SerializerMethodField()
    image = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'title', 'image', 'subcategories']

    def get_subcategories(self, obj):
        children = obj.subcategories.all()
        return CategorySerializer(children, many=True).data

    def get_image(self, obj):
        return {
            "src": obj.image_src,
            "alt": obj.image_alt,
        }


class SaleSerializer(serializers.ModelSerializer):
    images = serializers.SerializerMethodField()
    price = serializers.SerializerMethodField()

    class Meta:
        model = Sale
        fields = ['id', 'price', 'sale_price', 'date_from', 'date_to', 'title', 'images']

    def get_images(self, obj):
        return [{"src": img.src, "alt": img.alt} for img in obj.product.image_product.all()]

    def get_price(self, obj):
        return obj.product.price


class BannerImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = BannerImage
        fields = ['src', 'alt']


class BannerSerializer(serializers.ModelSerializer):
    images = BannerImageSerializer(many=True, read_only=True)
    tags = TagSerializer(many=True, read_only=True)
    category = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Banner
        fields = ['id', 'category', 'price', 'count', 'date',
            'title', 'description', 'freeDelivery',
            'images', 'tags', 'reviews', 'rating']
