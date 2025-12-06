from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    display_name = models.CharField(max_length=255, blank=True)
    dorm = models.CharField(max_length=255, blank=True)
    class_year = models.CharField(max_length=4, blank=True)
    profile_pic = models.ImageField(upload_to='profile_pics/', default='default.jpg')

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.display_name