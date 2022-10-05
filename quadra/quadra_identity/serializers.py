from rest_framework import serializers
from .models import *
from .udf import *
from django.contrib.auth.hashers import make_password


class client_register_serializer(serializers.ModelSerializer):

    class Meta:
        model = ClientInfo
        fields = ('first_name', 'last_name', 'email', 'email_verify', 'nation',
                  'password')

    def create(self, validated_data):
        password = make_password(validated_data.pop('password'))
        user_register = ClientInfo.objects.create(password=password,
                                                  **validated_data)
        return user_register


class professional_register_serializer(serializers.ModelSerializer):

    class Meta:
        model = ProfessionalInfo
        fields = ('first_name', 'last_name', 'email', 'email_verify', 'nation',
                  'mobile_no', 'mobile_verify', 'bio', 'job_description',
                  'password', 'experience', ' languages', 'skills',
                  'education')

    def create(self, validated_data):
        password = make_password(validated_data.pop('password'))
        user_register = ProfessionalInfo.objects.create(password=password,
                                                        **validated_data)
        return user_register
