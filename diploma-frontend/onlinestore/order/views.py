from django_extensions.management.commands.export_emails import full_name
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
from .models import Order, Product, Tag, Image
from .serializers import OrderSerializer
from django.utils.dateparse import parse_datetime
from django.shortcuts import get_object_or_404


@api_view(['GET'])
def get_orders(request):
    orders = Order.objects.filter(status='accepted')
    serializer = OrderSerializer(orders, many=True)
    return Response(serializer.data)


class OrdersView(APIView):
    def get(self, request):
        orders = Order.objects.all()
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        order_data = request.data.get('order')
        products_data = request.data.get('products', [])
        created_products = []

        for prod_data in products_data:
            tags = prod_data.pop('tags', [])
            images = prod_data.pop('images', [])
            # category_id = prod_data.pop('category')
            # category_obj = Category.objects.get(id=category_id)
            product = Product.objects.create(
                # category=category_obj,
                **{k: v for k, v in prod_data.items() if k not in ['id', 'date']}
            )
            product.date = parse_datetime(prod_data['date'])
            product.save()

            for tag in tags:
                tag_obj, _ = Tag.objects.get_or_create(
                    id=tag['id'], defaults={'name': tag['name']}
                )
                product.tags.add(tag_obj)

            for img in images:
                Image.objects.create(product=product, **img)

            created_products.append(product)

        order = Order.objects.create(
            full_name=order_data.get('fullname'),
            email=order_data.get('email'),
            phone=order_data.get('phone'),
            delivery=order_data.get('deliveryType'),
            payment=order_data.get('paymentType'),
            totalCost=order_data.get('totalCost', sum([p.price * p.count for p in created_products])),
            status=order_data.get('status', 'accepted'),
            city=order_data.get('city'),
            address=order_data.get('address'),
        )
        order.products.set(created_products)

        return Response({'orderId': order.id}, status=status.HTTP_201_CREATED)


class OrderDetailView(APIView):
    def get(self, request, id):
        order = get_object_or_404(Order, id=id)
        serializer = OrderSerializer(order)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request, id):
        order = get_object_or_404(Order, id=id)
        serializer = OrderSerializer(order, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message': "Order updated seccessfully"})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
