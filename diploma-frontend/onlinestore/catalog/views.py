import logging
from rest_framework import status
from rest_framework.generics import ListAPIView, RetrieveAPIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import CatalogItem, Product, Category, Sale, Banner
from .serializers import CatalogItemSerializer, ProductSerializer, CategorySerializer, SaleSerializer, BannerSerializer
from rest_framework.views import APIView
from django.http import JsonResponse

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')


class CategoryListView(APIView):
    def get(self, request):
        categories = Category.objects.filter(parent=None)
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductPagination(PageNumberPagination):
    page_size = 10
    page_query_param = 'currentPage'

    def get_paginated_response(self, data):
        return Response({
            'items': data,
            'currentPage': self.page.number,
            'lastPage': self.page.paginator.num_pages
        })


class CatalogView(APIView):
    def get(self, request):
        name = request.GET.get("filter[name]")
        min_price = request.GET.get("filter[minPrice]")
        max_price = request.GET.get("filter[maxPrice]")
        free_delivery = request.GET.get("filter[freeDelivery]")
        available = request.GET.get("filter[available]")
        sort_by = request.GET.get("sort")
        sort_type = request.GET.get("sortType")

        min_price = float(min_price) if min_price else None
        max_price = float(max_price) if max_price else None
        free_delivery = free_delivery == "true"
        available = available == "true"

        all_products = Product.objects.all()
        if min_price is not None:
            all_products = all_products.filter(price__gte=min_price)
        if max_price is not None:
            all_products = all_products.filter(price__lte=max_price)
        if free_delivery is not None:
            all_products = all_products.filter(freeDelivery=free_delivery)
        if available is not None:
            all_products = all_products.filter(count__gt=0 if available else 0)

        if min_price is not None:
            all_products = all_products.filter(price__gte=min_price)
        if max_price is not None:
            all_products = all_products.filter(price__lte=max_price)
        sort_list = ['price', 'rating', 'reviews', 'date']
        order_fields = []
        for field in sort_list:
            if field in sort_list:
                prefix = "-" if sort_type == "dec" else ""
                order_fields.append(f"{prefix}{field}")
        if order_fields:
            all_products = all_products.order_by(*order_fields)
        if free_delivery is not None:
            all_products = all_products.filter(freeDelivery=free_delivery)
        if available is not None:
            all_products = all_products.filter(count__gt=0 if available else 0)

        paginator = ProductPagination()
        page = paginator.paginate_queryset(all_products, request)
        serializer = ProductSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)


class CatalogPopularView(APIView):
    def get(self, request):
        popular_products = Product.objects.order_by('-reviews')[:10]
        serializer = ProductSerializer(popular_products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CatalogLimitedView(APIView):
    def get(self, request):
        limited_products = Product.objects.order_by('count')[:10]
        serializer = ProductSerializer(limited_products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class SalePagination(PageNumberPagination):
    page_size = 10
    page_query_param = 'currentPage'

    def get_paginated_response(self, data):
        return Response({
            "items": data,
            "currentPage": self.page.number,
            "lastPage": self.page.paginator.num_pages
        })


class SaleListView(APIView):
    def get(self, request):
        queryset = Sale.objects.select_related('product').prefetch_related('product__image_product').order_by('id')
        paginator = SalePagination()
        page = paginator.paginate_queryset(queryset, request)
        serializer = SaleSerializer(page, many=True)
        return paginator.get_paginated_response(serializer.data)


class BannerListView(APIView):
    def get(self, request):
        banners = Banner.objects.all()
        serializer = BannerSerializer(banners, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
def test_view(request):

    pass
