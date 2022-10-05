import math
import random
import base64
import secrets
import uuid
import requests
import json
from django.contrib.auth.hashers import make_password
from .models import *


def session_create(user_id, session_while, session_for):
    global user_token
    if session_while == "signup":
        user_token = f"{secrets.token_hex()}{make_password(session_while)}{uuid.uuid4()}"
        if session_for == "client":
            UserSessionToken.objects.create(client_id=user_id,
                                            token=user_token)
        elif session_for == "professional":
            UserSessionToken.objects.create(professional_id=user_id,
                                            token=user_token)
    if session_while == "login":
        user_token = f"{uuid.uuid4()}{make_password(session_while)}{secrets.token_hex()}"
        if session_for == "client":
            user_token_data = UserSessionToken.objects.filter(
                client_id=user_id)
        elif session_for == "professional":
            user_token_data = UserSessionToken.objects.filter(
                professional_id=user_id)
        if user_token_data.exists():
            user_token_data.update(token=user_token)
        else:
            if session_for == "client":
                UserSessionToken.objects.create(client_id=user_id,
                                                token=user_token)
            elif session_for == "professional":
                UserSessionToken.objects.create(professional_id=user_id,
                                                token=user_token)
    return user_token


def authenticate_user(user_id, user_token, role):
    try:
        if role == "client":
            user = UserSessionToken.objects.get(client_id=user_id)
            user_info_id = user.client_id
        elif role == "professional":
            user = UserSessionToken.objects.get(professional_id=user_id)
            user_info_id = user.professional_id
        return True if int(user_info_id) == int(
            user_id) and user.token == user_token else False
    except Exception as e:
        print(e)
        return False


def session_destroy(user_id, role):
    if role == "professional":
        UserSessionToken.objects.filter(professional_id=user_id).delete()
    elif role == "client":
        UserSessionToken.objects.filter(client_id=user_id).delete()
    return True


def generateOTP():
    digits = "0123456789"
    OTP = ""
    for _ in range(6):
        OTP += digits[math.floor(random.random() * 10)]
    return OTP


def check_user_exist(email):
    user_info = ProfessionalInfo.objects.filter(email=email)
    if user_info.exists():
        return True, "professional"
    else:
        user_info = ClientInfo.objects.filter(email=email)
        if user_info.exists():
            return True, "client"
        else:
            return False, "None"
    return False, "None"
