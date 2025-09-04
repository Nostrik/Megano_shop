import pytest
from django.urls import reverse
from catalog.models import Product, Tag, Category


@pytest.mark.django_db
def test_get_tags(client):
    tag1 = Tag.objects.create(name="Gaming")
    tag2 = Tag.objects.create(name="Music")

    url = reverse("get_tags")
    response = client.get(url)
    assert response.status_code == 200
    data = response.json()
    assert {"id": tag1.id, "name": "Gaming"} in data
    assert {"id": tag2.id, "name": "Music"} in data
