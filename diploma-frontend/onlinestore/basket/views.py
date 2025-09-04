from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Basket
from .serializers import BasketSerializer, BasketCreateSerializer
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated


class BasketListCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        basket = Basket.objects.filter(user=request.user)
        serializer = BasketSerializer(basket, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = BasketCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        basket_item = serializer.save(user=request.user)
        response_serializer = BasketSerializer(basket_item)
        return Response(response_serializer.data, status=status.HTTP_201_CREATED)


class BasketDetailAPIview(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        return get_object_or_404(Basket, pk=pk, user=user)

    def get(self, request, pk):
        basket = self.get_object(pk, request.user)
        serializer = BasketSerializer(basket)
        return Response(serializer.data)

    def delete(self, request, pk):
        basket = self.get_object(pk, request.user)
        basket.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
