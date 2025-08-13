from django.db import models
from django.contrib.auth.models import User

import os

def user_profile_image_path(instance, filename):
    return f"user_profiles/{instance.user.id}/{filename}"

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    photo = models.ImageField(upload_to=user_profile_image_path, blank=True, null=True)

    def save(self, *args, **kwargs):
        try:
            old_instance = Profile.objects.get(pk=self.pk)
            if old_instance.photo and old_instance.photo != self.photo:
                old_path = old_instance.photo.path
                if os.path.exists(old_path):
                    os.remove(old_path)
        except Profile.DoesNotExist:
            pass

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.photo and os.path.exists(self.photo.path):
            os.remove(self.photo.path)
        super().delete(*args, **kwargs)

    def __str__(self):
        return self.user.username