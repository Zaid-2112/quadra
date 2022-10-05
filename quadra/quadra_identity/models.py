from django.db import models
from datetime import datetime


# Model for Quadra client info
class ClientInfo(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    email_verify = models.BooleanField(default=False)
    nation = models.CharField(max_length=100, null=True, blank=True)
    password = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "client_info"


# Model for Quadra professional info
class ProfessionalInfo(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    first_name = models.CharField(max_length=100, null=True, blank=True)
    last_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(null=True, blank=True, unique=True)
    email_verify = models.BooleanField(default=False)
    nation = models.CharField(max_length=100, null=True, blank=True)
    mobile_no = models.CharField(max_length=15,
                                 null=True,
                                 blank=True,
                                 unique=True)
    mobile_verify = models.BooleanField(default=False)
    bio = models.TextField(null=True, blank=True)
    job_description = models.TextField(null=True, blank=True)
    password = models.TextField(null=True, blank=True)
    experience = models.PositiveIntegerField(null=True, blank=True)
    languages = models.TextField(null=True, blank=True)
    skills = models.TextField(null=True, blank=True)
    education = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "professional_info"


# Professional profile model
class ProfessionalProfile(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    professional = models.OneToOneField(ProfessionalInfo,
                                        on_delete=models.DO_NOTHING)
    image = models.ImageField(upload_to="professional_profile_image")
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.updated_at = datetime.now()
        return super(ProfessionalProfile, self).save(*args, **kwargs)

    class Meta:
        db_table = "professional_profile"


# User Session Token
class UserSessionToken(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    token = models.TextField(null=True, blank=True)
    client = models.ForeignKey(ClientInfo,
                               null=True,
                               blank=True,
                               on_delete=models.DO_NOTHING)
    professional = models.ForeignKey(ProfessionalInfo,
                                     null=True,
                                     blank=True,
                                     on_delete=models.DO_NOTHING)
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        self.updated_at = datetime.now()
        return super(UserSessionToken, self).save(*args, **kwargs)

    class Meta:
        db_table = "session_tokens"


# model for one time otp
class OneTimeOtp(models.Model):
    objects = None
    id = models.AutoField(primary_key=True)
    otp = models.CharField(
        max_length=6,
        null=True,
        blank=True,
    )
    expired = models.BooleanField(default=False)
    client = models.ForeignKey(ClientInfo,
                               null=True,
                               blank=True,
                               on_delete=models.DO_NOTHING)
    professional = models.ForeignKey(ProfessionalInfo,
                                     null=True,
                                     blank=True,
                                     on_delete=models.DO_NOTHING)
    created_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "user-otps"