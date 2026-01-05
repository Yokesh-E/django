from django.db import models

# Create your models here.

class Schedule_db (models.Model):

    schedule_name = models.CharField(max_length=500,null=True)
    schedule_date = models.DateField( auto_now=False, auto_now_add=False,null=True)
    schedule_time = models.TimeField( auto_now=False, auto_now_add=False,null=True)
    
