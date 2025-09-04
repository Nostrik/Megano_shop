from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import ProductSerializer, ReviewSerializer


# Заглушка продукта
PRODUCT = {
    "id": 123,
    "category": 55,
    "price": 500.67,
    "count": 12,
    "date": "Thu Feb 09 2023 21:39:52 GMT+0100 (Central European Standard Time)",
    "title": "video card",
    "description": "description of the product",
    "fullDescription": "full description of the product",
    "freeDelivery": True,
    "images": ["string"],
    "tags": ["string"],
    "reviews": [
        {
            "author": "Annoying Orange",
            "email": "no-reply@mail.ru",
            "text": "rewrewrwerewrwerwerewrwerwer",
            "rate": 4,
            "date": "2023-05-05 12:12",
        }
    ],
    "specifications": [{"name": "Size", "value": "XL"}],
    "rating": 4.6,
}


class ProductDetailView(APIView):
    """
    get:
    Get catalog item
    """

    def get(self, request, id):
        if int(id) != PRODUCT["id"]:
            return Response({"detail": "Not found"}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProductSerializer(PRODUCT)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductReviewView(APIView):
    """
    post:
    Post product review
    """

    def post(self, request, id):
        if int(id) != PRODUCT["id"]:
            return Response({"detail": "Not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = ReviewSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # эмулируем сохранение отзыва
        PRODUCT["reviews"].append(serializer.validated_data)

        return Response(PRODUCT["reviews"], status=status.HTTP_200_OK)
