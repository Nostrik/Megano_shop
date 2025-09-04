import json

import pytest
from django.urls import reverse
from rest_framework import status
from order.models import Order
from catalog.models import Product, Tag, Image, Category


@pytest.mark.django_db
def test_get_orders(client, sample_order):
    url = reverse('order:orders')
    response = client.get(url)
    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.data, list)
    assert response.data[0]['full_name'] == sample_order.full_name


@pytest.mark.django_db
def test_orders_view_get(client, sample_order):
    url = reverse('order:orders')
    response = client.get(url)
    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) >= 1


# @pytest.mark.django_db
# def test_orders_view_post(client):
#     url = reverse('order:orders')
#     category = Category.objects.create(title="Video Cards", image_src="/3.png", image_alt="alt category")
#     product = Product.objects.create(
#         title="Test Product",
#         description="Test description",
#         price=100,
#         count=1,
#         date="2025-06-01T12:00:00Z",
#         category=category,
#     )
#     payload = {
#         "order": {
#             "fullname": "Jane Smith",
#             "email": "jane@example.com",
#             "phone": "987654321",
#             "deliveryType": "pickup",
#             "paymentType": "cash",
#             "totalCost": 300,
#             "status": "accepted",
#             "city": "TestCity",
#             "address": "TestAddress"
#         },
#         "products": [
#             {
#                 "title": "Test Product",
#                 "description": "Test description",
#                 "price": 100,
#                 "count": 1,
#                 "date": "2025-06-01T12:00:00Z",
#                 "category": category.id,
#                 "tags": [{"id": 1, "name": "Tag1"}],
#                 "images": [{"url": "http://example.com/img.jpg"}]
#             }
#         ]
#     }
#     payload2 = {
#         "order": {
#             "fullname": "Jane Smith",
#             "email": "jane@example.com",
#             "phone": "987654321",
#             "deliveryType": "pickup",
#             "paymentType": "cash",
#             "totalCost": 300,
#             "status": "accepted",
#             "city": "TestCity",
#             "address": "TestAddress"
#         },
#         "products": [
#             {
#                 "title": product.title,
#                 "description": product.description,
#                 "price": product.price,
#                 "count": product.count,
#                 "date": product.date.isoformat(),
#                 "category": {
#                     "id": category.id,
#                     "title": category.title,
#                     "image_src": category.image_src,
#                     "image_alt": category.image_alt
#                 },
#                 "tags": [{"id": 1, "name": "Tag1"}],
#                 "images": [{"url": "http://example.com/img.jpg"}]
#             }
#         ]
#     }
#     response = client.post(url, data=json.dumps(payload), content_type='application/json')
#     assert response.status_code == status.HTTP_201_CREATED
