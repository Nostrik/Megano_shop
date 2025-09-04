from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    fullname = models.CharField(max_length=30, null=True)
    email = models.EmailField(max_length=30, null=True)
    phone = models.DecimalField(max_digits=12, default=0, decimal_places=2, null=True)
    avatar = models.ImageField(null=True, blank=True)

    def __str__(self):
        return f"User(pk={self.pk}, fullname={self.fullname!r})"


def profile_images_directory_path(instance: "ProfileImage", filename: str) -> str:
    return f"accounts/profile_{instance.profile.pk}/images/{filename}"


class ProfileImage(models.Model):
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='image')
    src = models.ImageField(upload_to=profile_images_directory_path, null=True)
    alt = models.CharField(max_length=20, null=True)
