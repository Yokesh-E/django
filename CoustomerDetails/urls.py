from django.urls import path
from .views import *


urlpatterns = [
    path("add/details/",addcustomer_details),
    path("orders/",orderpage)
]