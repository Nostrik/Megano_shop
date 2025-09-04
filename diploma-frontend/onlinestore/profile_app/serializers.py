from rest_framework import serializers


class AvatarSerializer(serializers.Serializer):
    src = serializers.CharField()
    alt = serializers.CharField(allow_blank=True, required=False)


class UserProfileSerializer(serializers.Serializer):
    fullname = serializers.CharField()
    email = serializers.EmailField()
    phone = serializers.CharField()
    avatar = AvatarSerializer()


class PasswordUpdateSerializer(serializers.Serializer):
    password = serializers.CharField(min_length=8)
