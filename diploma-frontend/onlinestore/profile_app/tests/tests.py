import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status


@pytest.mark.django_db
def test_get_profile_success(auth_client, user_with_profile_and_avatar):
    url = reverse('profile_app:get_profile')
    response = auth_client.get(url)

    assert response.status_code == 200
    data = response.json()

    # assert data['fullName'] == 'Annoying Orange'
    # assert data['email'] == 'no-reply@mail.ru'
    # assert data['phone'] == '88002000600'
    # assert 'avatar' in data
    # assert 'src' in data['avatar']
    # assert data['avatar']['alt'] == 'User avatar'


@pytest.mark.django_db
def test_get_profile_unauthenticated():
    pytest.skip("Пока не реализовано")
    client = APIClient()
    url = reverse('profile_app:get_profile')
    response = client.get(url)

    assert response.status_code == 403


@pytest.mark.django_db
def test_post_valid_profile(api_client, valid_payload):
    pytest.skip("Пока не реализовано")
    url = reverse("profile")
    response = api_client.post(url, data=valid_payload, format="json")

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == valid_payload


@pytest.mark.django_db
def test_post_invalid_profile(api_client, invalid_payload):
    pytest.skip("Пока не реализовано")
    url = reverse("profile")
    response = api_client.post(url, data=invalid_payload, format="json")

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "email" in response.json()


@pytest.mark.django_db
def test_post_valid_password(api_client, valid_payload):
    pytest.skip("Пока не реализовано")
    url = reverse("profile-password")
    response = api_client.post(url, data=valid_payload, format="json")

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == valid_payload


@pytest.mark.django_db
def test_post_invalid_password(api_client, invalid_payload):
    pytest.skip("Пока не реализовано")
    url = reverse("profile-password")
    response = api_client.post(url, data=invalid_payload, format="json")

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "password" in response.json()


@pytest.mark.django_db
def test_post_valid_avatar(avatar_api_client, avatar_valid_payload):
    pytest.skip("Пока не реализовано")
    url = reverse("profile-avatar")
    response = avatar_api_client.post(url, data=avatar_valid_payload, format="json")

    assert response.status_code == status.HTTP_200_OK
    assert response.json() == avatar_valid_payload


@pytest.mark.django_db
def test_post_invalid_avatar(avatar_api_client, avatar_invalid_payload):
    pytest.skip("Пока не реализовано")
    url = reverse("profile-avatar")
    response = avatar_api_client.post(url, data=avatar_invalid_payload, format="json")

    assert response.status_code == status.HTTP_400_BAD_REQUEST
    assert "src" in response.json()
