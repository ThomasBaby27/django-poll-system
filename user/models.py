from django.contrib.auth.models import AbstractUser
from django.db import models

# this is model for the user
class User(AbstractUser):
    email = models.EmailField(unique=True)          
    phone = models.CharField(max_length=15, blank=True, null=True)
    is_verified = models.BooleanField(default=False) 

    def __str__(self):
        return self.username
