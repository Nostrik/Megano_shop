from django.urls import path
from .views import UserProfileView, ProfilePasswordView, ProfileAvatarView

app_name = 'profile_app'

urlpatterns = [
    path('profile', UserProfileView.as_view(), name='get_profile'),
    path("profile/password", ProfilePasswordView.as_view(), name="profile-password"),
    path("profile/avatar", ProfileAvatarView.as_view(), name="profile-avatar"),
]