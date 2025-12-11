from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    
    balance = models.DecimalField(max_digits=20, decimal_places=2, default=10000.00)
    avatar = models.URLField(blank=True, null=True)
    followers_count = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.username} - ${self.balance}"