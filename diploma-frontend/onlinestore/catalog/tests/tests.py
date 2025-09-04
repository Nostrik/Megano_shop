import pytest
from datetime import date, timedelta
from django.urls import reverse
from rest_framework import status
from catalog.models import Product, Category, Sale, Banner


@pytest.mark.django_db
def test_category_list(client, parent_category, subcategory):
    url = reverse('catalog:categories')
    response = client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.data, list)
    assert len(response.data) == 1

    category = response.data[0]
    assert category["title"] == "Video Cards"
    assert "subcategories" in category
    assert len(category["subcategories"]) == 1
    assert category["subcategories"][0]["title"] == "NVIDIA"


@pytest.mark.django_db
def test_catalog_filtering(client):
    category = Category.objects.create(title="Video Cards", image_src="/3.png", image_alt="alt category")
    Product.objects.create(title="Product A", price=100, freeDelivery=True, count=10, category=category)
    Product.objects.create(title="Product B", price=200, freeDelivery=True, count=0, category=category)

    url = reverse('catalog:catalog')
    response = client.get(url, {
        "filter[minPrice]": "50",
        "filter[maxPrice]": "150",
        "filter[freeDelivery]": "true",
        "filter[available]": "true",
        "sort": "price",
        "sortType": "asc"
    })

    assert response.status_code == status.HTTP_200_OK
    assert response.data["items"][0]["title"] == "Product A"


@pytest.mark.django_db
def test_catalog_popular_view(client, create_products):
    create_products()

    response = client.get(reverse('catalog:popular'))
    assert response.status_code == status.HTTP_200_OK

    reviews = [product['reviews'] for product in response.data]
    assert reviews == sorted(reviews, reverse=True)


@pytest.mark.django_db
def test_catalog_limited_view(client, create_products):
    create_products()

    response = client.get(reverse('catalog:limited'))
    assert response.status_code == status.HTTP_200_OK

    counts = [product["count"] for product in response.data]
    assert counts == sorted(counts)


@pytest.mark.django_db
def test_sale_list_view(client):
    category = Category.objects.create(title="Video Cards", image_src="/3.png", image_alt="alt category")
    product = Product.objects.create(title="Test Product", price=100, freeDelivery=True, count=10, category=category)
    Sale.objects.create(
        product=product, sale_price=10, date_from=date.today(), date_to=date.today() + timedelta(days=30)
    )
    Sale.objects.create(
        product=product, sale_price=15, date_from=date.today(), date_to=date.today() + timedelta(days=30)
    )

    url = reverse('catalog:sales')

    response = client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert response.data['items'][0]['sale_price'] in ['10.00', '15.00']
    assert response.data['items'][1]['sale_price'] in ['10.00', '15.00']


@pytest.mark.django_db
def test_banner_list_view(client):
    category = Category.objects.create(title="Video Cards", image_src="/3.png", image_alt="alt category")
    banner1 = Banner.objects.create(title='Banner 1', price=100, count=1, category=category)
    banner2 = Banner.objects.create(title='Banner 2', price=200, count=2, category=category)

    url = reverse('catalog:banners')

    response = client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert isinstance(response.data, list)
    assert len(response.data) == 2
    assert any(b['title'] == 'Banner 1' for b in response.data)
    assert any(b['title'] == 'Banner 2' for b in response.data)
