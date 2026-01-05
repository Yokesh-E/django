from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class User(AbstractUser):
    
    mobile = models.IntegerField(default=0)
    data_of_birth = models.DateField(null=True)