from rest_framework import serializers
from .models import *
from quadra_identity.udf import *
from django.contrib.auth.hashers import make_password


class client_interest_serializers(serializers.ModelSerializer):

    class Meta:
        model = ClientInterest
        fields = ('task_name', 'task_description', 'area',)