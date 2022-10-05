from rest_framework import serializers
from .models import *
from quadra_identity.udf import *
from django.contrib.auth.hashers import make_password

from quadra_professional.models import ProfDesign


class professional_design_serializers(serializers.ModelSerializer):

    class Meta:
        model = ProfDesign
        fields = ('design', 'design_type',)