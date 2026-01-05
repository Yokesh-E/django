from django.urls import path
from .views import *


urlpatterns = [
    path("home/",homepage),
    path("contact/",contactpage),
    path("product/",productpage),
    path("addproduct/",addproduct),
    path("displayproduct/",displayproduct),
    path("deletepage/<int:id>/",delete_row,name="delete_record"),
    path("updaterecord/<int:id>/",updaterow,name="update_record")
]