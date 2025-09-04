from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .serializers import UserProfileSerializer, PasswordUpdateSerializer, AvatarSerializer


class UserProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        # avatar_data = {
        #     "src": user.profile.avatar.url if user.profile.avatar else "",
        #     "alt": "User avatar",
        # }

        data = {
            "fullname": user.get_full_name(),
            "email": user.profile.email,
            "phone": user.profile.phone,
            "avatar": user.profile.avatar,
        }

        return Response(data)

    def post(self, request):
        serializer = UserProfileSerializer(data=request.data)
        if serializer.is_valid():
            # Здесь можно обновить профиль пользователя в БД
            # user = request.user
            # user.full_name = serializer.validated_data['fullName']
            # user.email = serializer.validated_data['email']
            # user.phone = serializer.validated_data['phone']
            # user.save()
            #
            # или если это просто демо — возвращаем данные обратно
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfilePasswordView(APIView):
    def post(self, request):
        serializer = PasswordUpdateSerializer(data=request.data)
        if serializer.is_valid():
            # Здесь должна быть логика смены пароля у пользователя
            # Например:
            # request.user.set_password(serializer.validated_data["password"])
            # request.user.save()

            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileAvatarView(APIView):
    def post(self, request):
        serializer = AvatarSerializer(data=request.data)
        if serializer.is_valid():
            # Здесь можно было бы сохранить avatar к request.user.avatar
            # Например:
            # request.user.avatar_src = serializer.validated_data["src"]
            # request.user.avatar_alt = serializer.validated_data.get("alt", "")
            # request.user.save()

            return Response(serializer.validated_data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
