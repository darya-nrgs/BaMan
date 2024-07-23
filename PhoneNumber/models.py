from django.db import models
from user.models import Users
import re
import uuid
# Create your models here.
def validate_us_phone_number(value):
    pattern = r'^(?([0-9]{3}))?[-. ]?([0-9]{3})[-. ]?([0-9]{4})$'
    if not re.match(pattern, value):
        raise ValidationError("Invalid US phone number format. Please enter a valid 10-digit phone number (e.g., 555-123-4567).")

def validate_iranian_phone_number(value):
    pattern = r'^09\d{9}$'
    if not re.match(pattern, value):
        raise ValidationError("Invalid Iranian phone number format. Please enter a valid 11-digit phone number.")

class Phone_number(models.Model):
    phonenumber = models.CharField(max_length=11, blank=True, validators=[validate_iranian_phone_number])
    owner = models.ForeignKey(Users,on_delete=models.CASCADE , related_name="created%(app_label)s_%(class)s_related" , default=20)
    def __str__(self):
        return self.phonenumber