from django.db import transaction
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from quadra_identity.udf import authenticate_user
from .models import ProfCharge
from quadra_main.models import SubCategories

from .serializers import professional_design_serializers


@csrf_exempt
def professional_interest(request):
    try:
        with transaction.atomic():
            data = JSONParser().parse(request)
            if request.method == "POST":
                professional_id = data["professional_id"]
                user_token = data["user_token"]
                auth = data["auth"]
                architectural = data["architectural"]
                visualization = data["visualization"]
                price = data["price"]
                user_authenticate = authenticate_user(professional_id, user_token, auth)
                if user_authenticate:
                    if architectural != "" or None or "null":
                        for i in architectural:
                            SubCategories.objects.filter(categories_id=1, sub_categories=i).update(interest=True, professional_id=professional_id)
                    if visualization != "" or None or "null":
                        for i in visualization:
                            SubCategories.objects.filter(categories_id=2, sub_categories=i).update(interest=True, professional_id=professional_id)
                    ProfCharge.objects.create(price=price)
                    return JsonResponse({"status": "success", "message": "client interest"})
                return JsonResponse({"status": "failed", "message": "auth failed"})
            return JsonResponse({"status": "failed", "message": f"Not a valid request {request.method} "})
    except Exception as e:
        return JsonResponse({"status": "failed", "message": f"Unknown Error \n {e}"})


def prof_design(request):
    try:
        with transaction.atomic():
            data = JSONParser().parse(request)
            if request.method == "POST":
                professional_id = data["professional_id"]
                user_token = data["user_token"]
                auth = data["auth"]
                user_authenticate = authenticate_user(professional_id, user_token, auth)
                if user_authenticate:
                    data_ = professional_design_serializers(data=data)
                    if data_.is_valid():
                        data_.save(professional_id=professional_id)
                        return JsonResponse({"status": "success", "message": "design upload succsessfully"})
                    return JsonResponse({"status": "failed", "message": "form is not valid"})
                return JsonResponse({"status": "failed", "message": "auth failed"})
            return JsonResponse({"status": "failed", "message": f"Not a valid request {request.method} "})
    except Exception as e:
        return JsonResponse({"status": "failed", "message": f"Unknown Error \n {e}"})
