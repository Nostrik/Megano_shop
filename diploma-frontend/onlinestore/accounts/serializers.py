from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import Profile, ProfileImage
from django.contrib.auth.models import User


# class ProfileImageSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProfileImage
#         fields = ['id', 'src', 'alt']
#         extra_kwargs = {'profile': {'required': False}}
#
#
# class ProfileSerializer(serializers.ModelSerializer):
#     image = serializers.ImageField(required=False)
#
#     class Meta:
#         model = Profile
#         fields = ['id', 'user', 'fullname', 'email', 'phone', 'avatar', 'image']
#         extra_kwargs = {'user': {'required': False}}
#
#     def create(self, validated_data):
#         images_data = self.context.get('view').request.FILES
#         profile = Profile.objects.create(**validated_data)
#
#         for image_data in images_data.values():
#             ProfileImage.objects.create(profile=profile, src=image_data)
#
#         return profile
#
#
# class RegisterUserSerializer(serializers.Serializer):
#     name = serializers.CharField(max_length=100)
#     username = serializers.CharField(max_length=100)
#     password = serializers.CharField(max_length=100)
#
#     class Meta:
#         model = Profile
#         fields = ['user', ]
#
#
# class UserModelSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ['full_name', 'email', 'phone', 'avatar']

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['fullname', 'email', 'phone', 'avatar']


class UserSerializer(serializers.ModelSerializer):
    profile = ProfileSerializer(required=False)
    username = serializers.CharField(
        required=True,
        validators=[UniqueValidator(queryset=User.objects.all())]
    )

    class Meta:
        model = User
        fields = ['first_name', 'username', 'password', 'profile']

    def create(self, validated_data):
        profile_data = validated_data.pop('profile', {})
        user = User.objects.create_user(**validated_data)
        if profile_data:
            Profile.objects.create(user=user, **profile_data)
        return user
