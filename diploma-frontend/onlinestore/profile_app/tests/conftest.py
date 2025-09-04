import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from django.core.files.uploadedfile import SimpleUploadedFile
from decimal import Decimal
from accounts.models import Profile, ProfileImage

User = get_user_model()


@pytest.fixture
def user_with_profile_and_avatar(db):
    user = User.objects.create_user(
        username='testuser',
        password='password123',
    )

    profile = Profile.objects.create(
        user=user,
        fullname='Annoying Orange',
        email='no-reply@mail.ru',
        phone=Decimal('8800200060.00'),
    )

    avatar_content = (
        b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01'
        b'\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00'
        b'\x00\x00\nIDATx\xdac\x00\x01\x00\x00\x05\x00\x01'
        b'\x0d\n,\xb4\x00\x00\x00\x00IEND\xaeB`\x82'
    )
    image_file = SimpleUploadedFile(
        name='avatar.png',
        content=avatar_content,
        content_type='image/png'
    )

    ProfileImage.objects.create(
        profile=profile,
        src=image_file,
        alt='User avatar'
    )

    return user


@pytest.fixture
def auth_client(user_with_profile_and_avatar):
    client = APIClient()
    token, _ = Token.objects.get_or_create(user=user_with_profile_and_avatar)
    client.credentials(HTTP_AUTHORIZATION='Token ' + token.key)
    return client


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def valid_payload():
    return {
        "fullName": "Annoying Orange",
        "email": "no-reply@mail.ru",
        "phone": "88002000600",
        "avatar": {
            "src": "/3.png",
            "alt": "Image alt string"
        }
    }


@pytest.fixture
def avatar_api_client():
    return APIClient()


@pytest.fixture
def avatar_valid_payload():
    return {"src": "/3.png", "alt": "Image alt string"}


@pytest.fixture
def avatar_invalid_payload():
    return {"src": ""}  # src обязательное поле, не может быть пустым


@pytest.fixture
def invalid_payload():
    return {
        "fullName": "Annoying Orange",
        "email": "not-an-email",  # ❌ некорректный email
        "phone": "88002000600",
        "avatar": {
            "src": "/3.png",
            "alt": "Image alt string"
        }
    }
