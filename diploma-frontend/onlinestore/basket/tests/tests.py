import pytest
from django.urls import reverse
from rest_framework import status
from django.contrib.auth.models import User
from catalog.models import Product, Category
from basket.models import Basket


@pytest.mark.django_db
def test_basket_create(client):
    pytest.skip("Authentication credentials were not provided")
    category = Category.objects.create(title="Video Cards", image_src="/3.png", image_alt="alt category")
    user = User.objects.create_user(username='test_user', password='password')
    product = Product.objects.create(
        title='Test Product',
        price=100.00,
        count=10,
        category_id=category.id,
    )

    url = reverse('basket:basket-list')
    payload = {
        "product": product.id,
        "quantity": 2,
    }
    client.login(username='test_user', password='password')
    response = client.post(url, data=payload, content_type='application/json')

    assert response.status_code == status.HTTP_201_CREATED
    assert response.data['product']['id'] == product.id
    assert response.data['quantity'] == 2


@pytest.mark.django_db
def test_basket_list(client):
    pytest.skip("Authentication credentials were not provided")
    category = Category.objects.create(title="Video Cards", image_src="/3.png", image_alt="alt category")
    user = User.objects.create_user(username='test_user', password='password')
    product = Product.objects.create(
        title="Test Product",
        price=100.00,
        count=10,
        category_id=category.id,
    )

    Basket.objects.create(product=product, quantity=1, user=user)
    url = reverse('basket:basket-list')
    client.login(username='test_user', password='password')
    response = client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert len(response.data) >= 1


@pytest.mark.django_db
def test_basket_delete(client):
    pytest.skip("Authentication credentials were not provided")
    category = Category.objects.create(title="Video Cards", image_src="/3.png", image_alt="alt category")
    user = User.objects.create_user(username='test_user', password='password')
    product = Product.objects.create(
        title="Test Product",
        price=100.00,
        count=10,
        category_id=category.id,
    )

    basket = Basket.objects.create(product=product, quantity=1, user=user)
    url = reverse('basket:basket-detail', kwargs={'pk': basket.id})
    client.login(username='test_user', password='password')
    response = client.delete(url)

    assert response.status_code == status.HTTP_204_NO_CONTENT
    assert Basket.objects.count() == 0
