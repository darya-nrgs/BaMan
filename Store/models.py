from django.db import models
from user.models import Users
from PhoneNumber.models import Phone_number
# Create your models here.
class Store(models.Model):
    name = models.CharField(max_length=255) # Store name, can be derived from URL/phone
    store_url = models.URLField(blank=True, null=True) # Optional, store website URL
    phone_number = models.ForeignKey(Phone_number,on_delete=models.CASCADE,null=True ,related_name='store_phone')
    post_count = models.IntegerField(default=0)
    owner = models.ForeignKey(Users,on_delete=models.CASCADE , related_name="created%(app_label)s_%(class)s_related" , default=20)
    
    def __str__(self):
        return self.name