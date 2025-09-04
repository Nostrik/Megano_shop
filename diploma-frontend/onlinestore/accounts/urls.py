from django.urls import path


from .views import (
    SignUpView,
    SignInView,
    SingOutView,
)

app_name = 'accounts'

urlpatterns = [
    path('sign-up', SignUpView.as_view(), name='register'),
    path('sign-in', SignInView.as_view(), name='login'),
    path('sign-out', SingOutView.as_view(), name='logout'),
]
