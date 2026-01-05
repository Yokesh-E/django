from django.forms import ModelForm
from .models import *

class Customer_form(ModelForm):

    class Meta:
        model = Customer_db
        fields ="__all__"

class Order_form(ModelForm):
    
    class Meta:
        model = Order_db
        fields = ["product_data","customer_data","quantity"]
