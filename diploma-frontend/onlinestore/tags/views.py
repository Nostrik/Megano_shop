from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from catalog.models import Tag, Product
from .serializers import TagSerializer
from catalog.serializers import ProductSerializer


class TagListView(APIView):
    """
    get:
    Get tags
    """

    def get(self, request):
        category_id = request.query_params.get("categoryId")
        number = request.query_params.get("number")

        tags_qs = Tag.objects.all()
        # фильтрация по categoryId (если привязка к продуктам есть)
        if category_id:
            tags_qs = tags_qs.filter(product__category_id=category_id).distinct()

        if number:
            try:
                number = int(number)
                tags_qs = tags_qs[:number]
            except ValueError:
                pass

        serializer = TagSerializer(tags_qs, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductDetailView(APIView):
    """
    get:
    Get catalog item
    """

    def get(self, request, id):
        product = get_object_or_404(Product, pk=id)
        serializer = ProductSerializer(product)
        return Response(serializer.data, status=status.HTTP_200_OK)
