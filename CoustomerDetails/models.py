from django.db import models
from billingsystem.models import *

class Customer_db(models.Model):
    customer_name = models.CharField(max_length=50,null=True)
    customer_address= models.CharField(max_length=50,null=True)

    def __str__(self):
        return self.customer_name

class Order_db(models.Model):

    customer_data = models.ForeignKey(Customer_db,on_delete=models.CASCADE,null=True)
    product_data = models.ForeignKey(product_db,on_delete=models.SET_NULL,null=True)
    quantity = models.IntegerField(default=0)
    total = models.FloatField(default=0)
    gst_amount = models.FloatField(default=0)
    grant_total = models.FloatField(default=0)


   
