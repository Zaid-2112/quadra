from django.urls import path
from .views import *

urlpatterns = [
    path("client_interest", client_interest, name="interest"),
    ]
