from django.db import models
from BaMan import settings
from django.utils import timezone
from safedelete.models import SafeDeleteModel
from safedelete.models import SOFT_DELETE,UniqueConstraint,SOFT_DELETE_CASCADE
from user.models import Users
from PhoneNumber.models import Phone_number
import os
import uuid

def generate_random_filename(instance, filename):
    _, ext = os.path.splitext(filename)
    random_name = str(uuid.uuid4().hex)
    new_filename = f"{random_name}{ext}"
    return new_filename


class Category(models.Model):
  title = models.CharField(max_length=50 , unique=True)
  image = models.ImageField(upload_to=generate_random_filename, blank=True, max_length=300)  # Temporarily store locally
  Subcategory = models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True, related_name="categories") 
  def __str__(self):
    return self.title


class Hashtag(models.Model):    
    title=models.CharField(max_length=60 , unique=True )
    owner = models.ForeignKey(Users,on_delete=models.CASCADE , related_name="created%(app_label)s_%(class)s_related" , default=20)
    def __str__(self):
        return self.title
  

class Post(SafeDeleteModel):
    _safedelete_policy = SOFT_DELETE_CASCADE
    title=models.CharField(max_length=50)
    image = models.ImageField(upload_to = generate_random_filename , max_length = 300) #null = False
    seller_page_url = models.URLField(max_length=200 , blank=True, null= True)
    phone_number = models.ForeignKey(Phone_number,on_delete=models.CASCADE,null=True ,related_name='phone_number')
    #save it as a text file
    # phone_number = models.CharField(max_length=11, blank=True,validators=[validate_iranian_phone_number],null=True)
    category = models.ForeignKey(Category,null=True, blank=True, on_delete=models.SET_NULL , related_name='category')
    price = models.DecimalField(max_digits=10, decimal_places= 2  , default = 0.00)
    currency = models.CharField(max_length=10 , choices= [('USD' , 'US dollars'),('EUR', 'euro'),('GBP', 'British pound'),('RIAL', 'pehen')])
    caption = models.TextField(max_length=500)
    created_on = models.DateTimeField(auto_now_add=True)
    # owner = models.ForeignKey(settings.AUTH_USER_MODEL,null=True,on_delete=models.SET_NULL)
    owner = models.ForeignKey(Users,on_delete=models.CASCADE , related_name="created%(app_label)s_%(class)s_related" , default=20)
    hashtag = models.ForeignKey(Hashtag,null=True, blank=True, on_delete=models.SET_NULL , related_name='hashtag')
    def __str__(self):
        return str(self.id)

    def total_likes(self):
        return self.likes.count()