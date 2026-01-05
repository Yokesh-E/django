from django.forms import ModelForm
from .models import *

class Product_form(ModelForm):

    class Meta:
        model = product_db
        fields ="__all__"

    


