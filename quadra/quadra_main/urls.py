from django.urls import path
from .views import *

urlpatterns = [
            path("categories", categories, name="categories"),
            path("sub_categories", subcategories, name="subcategories"),
]