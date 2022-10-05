from django.db import models


# Create your models here.
from quadra_identity.models import ProfessionalInfo


class ProfCharge(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    price = models.IntegerField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "prof_charge"


class ProfDesign(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    design = models.FileField(upload_to="files", null=True, blank=True)
    design_type = models.BooleanField()
    professional = models.ForeignKey(ProfessionalInfo, on_delete=models.DO_NOTHING)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "prof_design"

