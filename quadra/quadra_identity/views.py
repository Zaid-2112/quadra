from django.db import transaction
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from django.contrib.auth.hashers import make_password, check_password
from .models import *
from .serializers import *
from .udf import *
from .forms import *
from django.contrib.sites.shortcuts import get_current_site
from django.contrib.auth.hashers import check_password, make_password
from django.conf import settings
from django.core.mail import send_mail


# Registration of Client
@csrf_exempt
def client_signup(request):
    try:
        with transaction.atomic():
            user_data = JSONParser().parse(request)
            if request.method == "POST":
                user_email = user_data["email"]
                if not check_user_exist(user_email)[0]:
                    client_register = client_register_serializer(
                        data=user_data)
                    if client_register.is_valid():
                        client_data = client_register.save()
                        session_token = session_create(client_data.id,
                                                       "signup", "client")
                        # client_wallet
                        return JsonResponse({
                            "status": "Success",
                            "message": "Client signup Successfully",
                            "data": {
                                "user_id": client_data.id,
                                "user_token": session_token,
                                "role": "client"
                            }
                        })
                    return JsonResponse({
                        "status": "Failed",
                        "error_code": settings.ERROR_INVALID_DATA,
                        "message": "Invalid data"
                    })
                return JsonResponse({
                    "status": "Failed",
                    "error_code": settings.ERROR_ERROR_EXIST,
                    "message": "Email is already registered"
                })
            return JsonResponse({
                "status":
                "Failed",
                "error_code":
                settings.ERROR_INVALID_REQUEST,
                "message":
                f"Not a valid request {request.method}"
            })
    except Exception as e:
        return JsonResponse({
            "status": "Failed",
            "error_code": settings.ERROR_ERROR_UNKNOWN,
            "message": f"Unknown Error - {e}"
        })


# Registration of Professional
@csrf_exempt
def professional_signup(request):
    try:
        with transaction.atomic():
            user_data = JSONParser().parse(request)
            if request.method == "POST":
                user_email = user_data["email"]
                if not check_user_exist(user_email)[0]:
                    professional_register = professional_register_serializer(
                        data=user_data)
                    if professional_register.is_valid():
                        professional_data = professional_register.save()
                        session_token = session_create(professional_data.id,
                                                       "signup",
                                                       "professional")
                        # professional _wallet
                        return JsonResponse({
                            "status": "Success",
                            "message": "Professional signup Successfully",
                            "data": {
                                "user_id": professional_data.id,
                                "user_token": session_token,
                                "role": "professional"
                            }
                        })
                    return JsonResponse({
                        "status": "Failed",
                        "error_code": settings.ERROR_INVALID_DATA,
                        "message": "Invalid data"
                    })
                return JsonResponse({
                    "status": "Failed",
                    "error_code": settings.ERROR_ERROR_EXIST,
                    "message": "Email is already registered"
                })
            return JsonResponse({
                "status":
                "Failed",
                "error_code":
                settings.ERROR_INVALID_REQUEST,
                "message":
                f"Not a valid request {request.method}"
            })
    except Exception as e:
        return JsonResponse({
            "status": "Failed",
            "error_code": settings.ERROR_ERROR_UNKNOWN,
            "message": f"Unknown Error - {e}"
        })


# Profile of Professional add and update
@csrf_exempt
def professional_profile(request):
    try:
        with transaction.atomic():
            user_id = request.POST.get("user_id")
            user_token = request.POST.get("user_token")
            user_role = request.POST.get("role")
            if authenticate_user(user_id, user_token, user_role):
                if request.method == "POST":
                    try:
                        user_data = ProfessionalProfile.objects.get(
                            professional_id=user_id)
                        form = ProfessionalProfileForm(request.POST or None,
                                                       request.FILES or None,
                                                       instance=user_data)
                        action = "updated"
                    except:
                        form = ProfessionalProfileForm(request.POST or None,
                                                       request.FILES or None)
                        action = "added"
                    if form.is_valid():
                        partial_form = form.save(commit=False)
                        partial_form.professional_id = user_id
                        partial_form.save()
                        profile_url = f"http://{get_current_site(request).domain}/media/{partial_form.image}"
                        return JsonResponse({
                            "status": "Success",
                            "message": f"Profile {action} Successfully",
                            "data": {
                                "user_id": user_id,
                                "user_token": user_token,
                                "profile_url": profile_url
                            }
                        })
                    return JsonResponse({
                        "status": "Failed",
                        "error_code": settings.ERROR_INVALID_DATA,
                        "message": form.errors
                    })
                return JsonResponse({
                    "status":
                    "Failed",
                    "error_code":
                    settings.ERROR_INVALID_REQUEST,
                    "message":
                    f"Not a valid request {request.method}"
                })
            return JsonResponse({
                "status": "Failed",
                "error_code": settings.ERROR_USER_NOT_AUTHENTICATED,
                "message": "Not authenticated"
            })
    except Exception as e:
        return JsonResponse({
            "status": "Failed",
            "error_code": settings.ERROR_ERROR_UNKNOWN,
            "message": f"Unknown Error - {e}"
        })


# LOGIN VIEW
@csrf_exempt
def login(request):
    try:
        with transaction.atomic():
            data = JSONParser().parse(request)
            user_role = data['role']
            if request.method == 'POST':
                user_name = data['user_name']
                password = data['password']
                if user_role == "professional":
                    if "@" in user_name:
                        user_data = ProfessionalInfo.objects.filter(
                            email=user_name)
                        login_via = "email"
                    else:
                        user_data = ProfessionalInfo.objects.filter(
                            mobile_no=user_name)
                        login_via = "mobile_no"
                elif user_role == "client":
                    if "@" in user_name:
                        user_data = ClientInfo.objects.filter(email=user_name)
                        login_via = "email"
                    else:
                        user_data = ProfessionalInfo.objects.filter(
                            mobile_no=user_name)
                        login_via = "mobile_no"
                else:
                    return JsonResponse({
                        "status": "Failed",
                        "error_code": settings.ERROR_INVALID_DATA,
                        "message": f"Invalid Role {user_role}"
                    })
                if user_data.exists():
                    user_data = user_data[0]
                    if check_password(password, user_data.password):
                        session_token = session_create(user_data.id, "login",
                                                       user_role)
                        return JsonResponse({
                            "status": "Success",
                            "message": f"Login Successfully",
                            "data": {
                                "user_id": user_data.id,
                                "user_token": session_token,
                                "role": user_role
                            }
                        })
                    return JsonResponse({
                        "status": "Failed",
                        "error_code": settings.ERROR_INVALID_DATA,
                        "message": "Password not match",
                    })

                return JsonResponse({
                    "status": "Failed",
                    "error_code": settings.ERROR_NOT_EXIST,
                    "message": "User not found"
                })
            return JsonResponse({
                "status":
                "Failed",
                "error_code":
                settings.ERROR_INVALID_REQUEST,
                "message":
                f"Not a valid request {request.method}"
            })
    except Exception as e:
        return JsonResponse({
            "status": "Failed",
            "error_code": settings.ERROR_ERROR_UNKNOWN,
            "message": f"Unknown Error - {e}"
        })


# USER Logout view
@csrf_exempt
def logout(request):
    try:
        with transaction.atomic():
            if request.method == "POST":
                data = JSONParser().parse(request)
                user_id = data['user_id']
                user_token = data['user_token']
                user_role = data['role']
                if authenticate_user(user_id, user_token, user_role):
                    session_delete = session_destroy(user_id, user_role)
                    return JsonResponse({
                        "status": "Success",
                        "message": "Logout Successfully"
                    })
                return JsonResponse({
                    "status": "Failed",
                    "error_code": settings.ERROR_USER_NOT_AUTHENTICATED,
                    "message": "Not authenticated"
                })
            return JsonResponse({
                "status":
                "Failed",
                "error_code":
                settings.ERROR_INVALID_REQUEST,
                "message":
                f"Not a valid request {request.method}"
            })
    except Exception as e:
        return JsonResponse({
            "status": "Failed",
            "error_code": settings.ERROR_ERROR_UNKNOWN,
            "message": f"Unknown Error - {e}"
        })


# USER Password reset view
@csrf_exempt
def forget_password(request):
    try:
        with transaction.atomic():
            if request.method == "POST":
                data = JSONParser().parse(request)
                user_email = data["email"]
                check_user = check_user_exist(user_email)
                if check_user[0]:
                    user_role = data["role"]
                    otp_send = data["otp"]
                    password = data["password"]
                    if user_role == "professional":
                        user_data = ProfessionalInfo.objects.filter(
                            email=user_email)
                        user_otp = OneTimeOtp.objects.get(
                            professional_id=user_data[0].id)
                        otp_id = user_otp.id
                    elif user_role == "client":
                        user_data = ClientInfo.objects.filter(email=user_email)
                        user_otp = OneTimeOtp.objects.get(
                            client_id=user_data[0].id)
                        otp_id = user_otp.id
                    if otp_send == user_otp.otp:
                        new_pass = make_password(password)
                        user_data.update(password=new_pass)
                        OneTimeOtp.objects.filter(id=otp_id).update(
                            expired=True)
                        return JsonResponse({
                            "status":
                            "Success",
                            "message":
                            "Password Updated Successfully"
                        })
                    return JsonResponse({
                        "status": "Failed",
                        "error_code": settings.ERROR_NOT_MATCH,
                        "message": f"Otp not match"
                    })
                else:
                    return JsonResponse({
                        "status":
                        "Failed",
                        "error_code":
                        settings.ERROR_NOT_EXIST,
                        "message":
                        "No User found, Enter a valid Email"
                    })
            return JsonResponse({
                "status":
                "Failed",
                "error_code":
                settings.ERROR_INVALID_REQUEST,
                "message":
                f"Not a valid request {request.method}"
            })
    except Exception as e:
        return JsonResponse({
            "status": "Failed",
            "error_code": settings.ERROR_ERROR_UNKNOWN,
            "message": f"Unknown Error - {e}"
        })


# OTP Generation
@csrf_exempt
def generate_otp(request):
    try:
        with transaction.atomic():
            if request.method == "POST":
                data = JSONParser().parse(request)
                user_email = data["email"]
                otp = generateOTP()
                check_user = check_user_exist(user_email)
                if check_user[0]:
                    user_role = check_user[1]
                    if user_role == "professional":
                        user_data = ProfessionalInfo.objects.get(
                            email=user_email)
                        OneTimeOtp.objects.filter(
                            professional_id=user_data.id).delete()
                        OneTimeOtp.objects.create(otp=otp,
                                                  professional_id=user_data.id)
                    elif user_role == "client":
                        user_data = ClientInfo.objects.get(email=user_email)
                        OneTimeOtp.objects.filter(
                            client_id=user_data.id).delete()
                        OneTimeOtp.objects.create(otp=otp,
                                                  client_id=user_data.id)
                    send_mail("OTP",
                              f"Your one time password reset OTP is {otp}",
                              settings.EMAIL_HOST_USER, (user_email, ),
                              fail_silently=False)
                    return JsonResponse({
                        "status": "Success",
                        "message": "OTP send Successfully",
                        "data": {
                            "user_role": user_role
                        }
                    })
                else:
                    return JsonResponse({
                        "status":
                        "Failed",
                        "error_code":
                        settings.ERROR_NOT_EXIST,
                        "message":
                        "No User found, Enter a valid Email"
                    })
            return JsonResponse({
                "status":
                "Failed",
                "error_code":
                settings.ERROR_INVALID_REQUEST,
                "message":
                f"Not a valid request {request.method}"
            })
    except Exception as e:
        return JsonResponse({
            "status": "Failed",
            "error_code": settings.ERROR_ERROR_UNKNOWN,
            "message": f"Unknown Error - {e}"
        })




