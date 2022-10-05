from django.db import models
from quadra_identity.models import ClientInfo
from quadra_main.models import Categories, SubCategories


class ClientInterest(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    task_name = models.CharField(max_length=100, null=True, blank=True)
    task_description = models.TextField()
    area = models.CharField(max_length=100, null=True, blank=True)
    client = models.ForeignKey(ClientInfo, on_delete=models.DO_NOTHING)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "client_interest"


class FilesUploads(models.Model):
    objects = None
    id = models.AutoField(primary_key=-True)
    file_name = models.CharField(max_length=50, null=True, blank=True)
    file_path = models.FileField(upload_to="")
    interest = models.ForeignKey(ClientInterest, on_delete=models.DO_NOTHING)
    client = models.ForeignKey(ClientInfo, on_delete=models.DO_NOTHING)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "files_uploads"
