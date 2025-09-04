import pytest
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token


@pytest.mark.django_db
def test_sign_up(api_client):
    url = reverse('accounts:register')
    data = {
        'username': 'newuser',
        'password': 'pass123',
        'name': 'New User',
    }
    response = api_client.post(url, data, format='json')

    assert response.status_code == status.HTTP_201_CREATED
    assert 'token' in response.data


@pytest.mark.django_db
def test_sign_in(api_client, create_user):
    user = create_user(username='testuser', password='testpassword')
    url = reverse('accounts:login')
    data = {
        'username': 'testuser',
        'password': 'testpassword',
    }
    response = api_client.post(url, data, format='json')

    assert response.status_code == status.HTTP_200_OK
    assert 'token' in response.data


@pytest.mark.django_db
def test_sign_out(api_client, create_user):
    user = create_user(username='testuser', password='testpassword')
    token = Token.objects.create(user=user)

    api_client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

    url = reverse('accounts:logout')
    response = api_client.post(url, {}, format='json')

    assert response.status_code == status.HTTP_200_OK
    assert not Token.objects.filter(user=user).exists()
