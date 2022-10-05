from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import logging
from rest_framework.parsers import JSONParser
from .models import *


@csrf_exempt
def categories(request):
    try:
        if request.method == "POST":
            data = JSONParser().parse(request)
            Categories.objects.create(categories=data["categories"])
            return JsonResponse({"status": "Success", "message": "Categories added Successfully"})
        return JsonResponse({"status": "Failed", "error_code": "Invalid Request",
                             "message": f"Method is not valid {request.method}"})
    except Exception as e:
        logging.error(e)
        return JsonResponse({"status": "Failed", "error_code": "Unknown", "message": f"Unknown error \n {e}"})


@csrf_exempt
def subcategories(request):
    try:
        if request.method == "POST":
            data = JSONParser().parse(request)
            SubCategories.objects.create(sub_categories=data["sub_categories"], categories_id=data["categories_id"])
            return JsonResponse({"status": "Success", "message": "SubCategories added Successfully"})
        return JsonResponse({"status": "Failed", "error_code": "Invalid Request",
                             "message": f"Method is not valid {request.method}"})
    except Exception as e:
        logging.error(e)
        return JsonResponse({"status": "Failed", "error_code": "Unknown", "message": f"Unknown error \n {e}"})


@csrf_exempt
def projects(request):
    try:
        pass
    except:
        pass


@csrf_exempt
def liked(request):
    try:
        pass
    except:
        pass
