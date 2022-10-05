from django import forms
from .models import *


class ProfessionalProfileForm(forms.ModelForm):

    class Meta:
        model = ProfessionalProfile
        fields = ('image', )
