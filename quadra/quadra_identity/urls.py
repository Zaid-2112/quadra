from django.urls import path
from .views import *

urlpatterns = [
    path("signup_client", client_signup, name="client_signup"),
    path("signup_professional",
         professional_signup,
         name="professional_signup"),
    path("professional_profile",
         professional_profile,
         name="professional_profile"),
    path("account-login", login, name="login_user"),
    path("logout", logout, name="logout"),
    path("forget-password", forget_password, name="forget-password"),
    path("generate-otp", generate_otp, name="generate_otp"),
    # path("login", user_login, name="login"),
    # path("logout", user_logout, name="logout"),
]
