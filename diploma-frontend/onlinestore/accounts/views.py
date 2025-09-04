import json
import logging

from rest_framework import status
from rest_framework.authtoken.admin import User
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth import authenticate, login, logout

from .serializers import UserSerializer
from .models import Profile

from termcolor import colored

logging.basicConfig(level=logging.DEBUG, format='%(asctime)s - %(levelname)s - %(message)s')
# log = logging.getLogger("accounts_views")


class SignUpView(APIView):
    def post(self, request):
        if request.data.get('username'):
            name = request.data.get('name')
            username = request.data.get('username')
            password = request.data.get('password')
            logging.debug(f"name: {name}")
            logging.debug(f"username: {username}")
            logging.debug(f"password: {password}")
            serializer = UserSerializer(data=request.data)
        else:
            logging.debug("strange format")
            data_string = list(request.data.keys())[0]
            data_dict = json.loads(data_string)
            name = data_dict.get('name')
            username = data_dict.get('username')
            password = data_dict.get('password')
            logging.debug(f"name: {name}")
            logging.debug(f"username: {username}")
            logging.debug(f"password: {password}")
            logging.debug(data_dict)
            serializer = UserSerializer(data=data_dict)

        if serializer.is_valid(raise_exception=True):
            serializer.save()
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']
            logging.debug(f"username: {username}")
            logging.debug(f"password: {password}")
            user, created = User.objects.get_or_create(username=username)
            if not created:
                logging.info(f"New User has been created {username}")
                user.first_name = name
                user.set_password(password)
                user.save()
            else:
                logging.info(f"User already exists")
            token, _ = Token.objects.get_or_create(user=user)

            response_data = {
                'token': token.key
            }
            return Response(response_data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SignInView(APIView):
    def post(self, request):
        # Получаем данные из запроса
        if request.data.get('username'):
            username = request.data.get('username')
            password = request.data.get('password')
            logging.debug(f"username: {username}")
            logging.debug(f"password: {password}")
        else:
            logging.debug("strange format")
            data_string = list(request.data.keys())[0]
            data_dict = json.loads(data_string)
            username = data_dict.get('username')
            password = data_dict.get('password')
            logging.debug(f"username: {username}")
            logging.debug(f"password: {password}")
        response_data = {}
        try:
            user = User.objects.get(username=username)
            logging.info("Catch User")
            response_data['user_id'] = user.id
            response_data['username'] = user.username
            user = authenticate(request, username=username, password=password)
            if user is not None:
                token, created = Token.objects.get_or_create(user=user)
                response_data['token'] = token.key
                login(request, user)
        except User.DoesNotExist:
            logging.info("User NOT found")
            response_data['error'] = 'User not found'
            return Response(response_data, status=status.HTTP_404_NOT_FOUND)
        return Response(response_data, status=status.HTTP_200_OK)


class SingOutView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):

        try:
            token = Token.objects.get(user=request.user)
            token.delete()
        except Token.DoesNotExist:
            pass

        logout(request)
        return Response({'message': 'Successfully logged out.'}, status=status.HTTP_200_OK)
