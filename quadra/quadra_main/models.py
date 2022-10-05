from django.db import models


# Create your models here.
# class Services(models.Model):
#     objects = None
#     id = models.AutoField(primary_key=True)
#     services = models.CharField(max_length=50, null=True, blank=True)
#     created_at = models.DateTimeField()
#
#     class Meta:
#         db_table = "services"
from quadra_identity.models import ClientInfo, ProfessionalInfo


class Categories(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    categories = models.CharField(max_length=100, null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)

    # created_at = models.DateTimeField()

    class Meta:
        db_table = "categories"


class SubCategories(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    sub_categories = models.CharField(max_length=100, null=True, blank=True)
    interest = models.BooleanField(default=False)
    categories = models.ForeignKey(Categories, on_delete=models.DO_NOTHING)
    client = models.ForeignKey(ClientInfo, null=True, on_delete=models.DO_NOTHING)
    professional = models.ForeignKey(ProfessionalInfo, null=True, on_delete=models.DO_NOTHING)
    created_at = models.DateTimeField(auto_now=True)


    class Meta:
        db_table = "sub_categories"
