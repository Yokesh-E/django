from django.urls import path
from .views import *

urlpatterns = [
    path("add/",adds),
    path("display/",display_s),
    path("delete/<int:id>/",delete_s,name="delete_record"),
    path("update/<int:id>/",update_sc,name="update_record"),
]