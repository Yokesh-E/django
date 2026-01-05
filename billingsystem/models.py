from django.db import models


class product_db(models.Model):
    
    product_code = models.CharField(max_length=50,null=True)
    product_name = models.CharField(max_length=50,null=True)
    product_price = models.FloatField(default=0)
    product_quantity = models.IntegerField(default=0)
    gst= models.IntegerField(default=0)
    product_brand= models.CharField(max_length=50,null=True)
    


    def __str__(self):
        return self.product_name +" "+self. product_code