from django.core.validators import RegexValidator
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone
from django.db import models
from safedelete.models import SafeDeleteModel
# from django_prometheus.models import ExportModelOperationsMixin
from safedelete.models import SOFT_DELETE, UniqueConstraint, SOFT_DELETE_CASCADE
from django.db.models import Q
from django.core.exceptions import ValidationError

# customizable user model :AbstractBaseUser
class MyUserManager(BaseUserManager):
    
    def create_user(self , username ,email, password=None):
        if not username:
            raise ValueError('نام کاربری را وارد کنید')
        if not email:
            raise ValueError('Users must have an email address.')

        user = self.model(username=username, email=self.normalize_email(email))
        user.set_password(password)
        # if phone_number:
        #     phone_obj = Phone_number.objects.create(phonenumber=phone_number)
        #     user.phone_number = phone_obj
        user.save()

        return user

    def create_superuser(self,username, email=None, password=None):
        if not password:
            raise ValueError("User must have a password")
        if not username:
            raise ValueError("User must have a full name")

        user = self.model(username = username,email=None)
        user.set_password(password)
        user.is_superuser=True
        user.is_admin = True
        user.is_staff = True
        user.is_active = True
        user.is_verified = True
        user.save(using=self._db)
        return user

    def create_staff(self ,username, email , password=None):
        user = self.create_user(email ,username, password=password)
        user.is_staff=True
        user.save(using=self._db)
        return user

# Phone Number Validators (You'll likely need both for different validation scenarios)
# def validate_iranian_phone_number(value):
#     pattern = r'^09d{9}$'
#     if not re.match(pattern, value):
#         raise ValidationError("Invalid Iranian phone number format. Please enter a valid 11-digit phone number.")

# def validate_us_phone_number(value):
#     pattern = r'^(?([0-9]{3}))?[-. ]?([0-9]{3})[-. ]?([0-9]{4})$'
#     if not re.match(pattern, value):
#         raise ValidationError("Invalid US phone number format. Please enter a valid 10-digit phone number (e.g., 555-123-4567).")
      

class Users(AbstractBaseUser , PermissionsMixin,SafeDeleteModel): 
    _safedelete_policy = SOFT_DELETE_CASCADE
    usernamee = RegexValidator(r'^[A-Za-z0-9]+$')
    username = models.CharField(max_length=50 , db_index=True,unique=True, validators=[usernamee ], error_messages={'invalid_choice': 'INVALID!!11'})
    fname = models.CharField(max_length=50 ) 
    lname= models.CharField(max_length=50 )
    email = models.EmailField(max_length=50 ,null=True,unique=True)
    # phone_number_us = models.CharField(max_length=11, blank=True,validators=[validate_us_phone_number],null=True)
    is_verified = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default= False) 
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)  
    updated_at = models.DateTimeField(auto_now_add=True)
    date_joined = models.DateTimeField(default=timezone.now)
    is_deleted = models.BooleanField( default=False) 

    objects = MyUserManager()
    USERNAME_FIELD = 'username'
    REQUIRED_FIELD = ['email']
    


    def has_perm(self, perm, obj=None):
        "Does the user have a specific permission?"
        # Simplest possible answer: Yes, always
        return True
    
    def has_module_perms(self, app_label):
        "Does the user have permissions to view the app `app_label`?"
        # Simplest possible answer: Yes, always
        return True

    def tokens(self):
        pass
