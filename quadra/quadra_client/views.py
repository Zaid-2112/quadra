from django.db import transaction
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.parsers import JSONParser
from quadra_identity.udf import authenticate_user
from .serializers import client_interest_serializers
from quadra_main.models import SubCategories


@csrf_exempt
def client_interest(request):
    try:
        with transaction.atomic():
            data = JSONParser().parse(request)
            if request.method == "POST":
                client_id = data["client_id"]
                user_token = data["user_token"]
                auth = data["auth"]
                architectural = data["architectural"]
                visualization = data["visualization"]
                print(architectural, visualization, "dfsfgdj")
                user_authenticate = authenticate_user(client_id, user_token, auth)
                if user_authenticate:
                    data_ = client_interest_serializers(data=data)
                    if data_.is_valid():
                        data_.save(client_id=client_id)
                        if architectural != "" or None or "null":
                            for i in architectural:
                                test = SubCategories.objects.filter(categories_id=1, sub_categories=i).update(
                                    interest=True, client_id=client_id)
                                print(test, "cjs")
                        if visualization != "" or None or "null":
                            for i in visualization:
                                SubCategories.objects.filter(categories_id=2, sub_categories=i).update(interest=True, client_id=client_id)
                        return JsonResponse({"status": "success", "message": "client interest"})
                return JsonResponse({"status": "failed", "message": "auth failed"})
            return JsonResponse({"status": "failed", "message": f"Not a valid request {request.method} "})
    except Exception as e:
        return JsonResponse({"status": "failed", "message": f"Unknown Error \n {e}"})
