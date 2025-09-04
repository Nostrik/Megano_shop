import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_get_product(client):
    url = reverse("get_product__id_", kwargs={"id": 123})
    response = client.get(url)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 123
    assert "reviews" in data
    assert isinstance(data["reviews"], list)


@pytest.mark.django_db
def test_get_product_not_found(client):
    url = reverse("get_product__id_", kwargs={"id": 999})
    response = client.get(url)
    assert response.status_code == 404


@pytest.mark.django_db
def test_post_review(client):
    url = reverse("post_product__id__review", kwargs={"id": 123})
    payload = {
        "author": "Test User",
        "email": "test@mail.ru",
        "text": "nice product!",
        "rate": 5,
        "date": "2025-01-01 10:00",
    }
    response = client.post(url, payload, content_type="application/json")
    assert response.status_code == 200
    data = response.json()
    assert any(r["author"] == "Test User" for r in data)


@pytest.mark.django_db
def test_post_review_invalid(client):
    url = reverse("post_product__id__review", kwargs={"id": 123})
    payload = {
        "author": "Bad User",
        # email пропущен
        "text": "invalid review",
        "rate": 5,
        "date": "2025-01-01 10:00",
    }
    response = client.post(url, payload, content_type="application/json")
    assert response.status_code == 400
