from django.forms import ModelForm
from .models import *


class Routine_form(ModelForm):

    class Meta:
        model = Schedule_db
        fields ="__all__"