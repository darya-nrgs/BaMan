from django.db import models
from BaMan import settings
from django.utils import timezone
from safedelete.models import SafeDeleteModel
from safedelete.models import SOFT_DELETE,UniqueConstraint,SOFT_DELETE_CASCADE

# Create your models here.
class Hashtag(models.Model):    
    title=models.CharField(max_length=60 , unique=True )
    def __str__(self):
        return self.title


def generate_random_filename(instance, filename):
    _, ext = os.path.splitext(filename)
    random_name = str(uuid.uuid4().hex)
    new_filename = f"{random_name}{ext}"
    return new_filename

def validate_phone_number(value):
    pattern = r'^09\d{9}$'  # Replace this with your desired regex pattern for phone numbers
    if not re.match(pattern, value):
        raise ValidationError("Invalid phone number format. Please enter a valid 11-digit phone number.")

class Post(SafeDeleteModel):
    _safedelete_policy = SOFT_DELETE_CASCADE
    title = models.CharField(max_length=50)
    image = models.ImageField(upload_to = generate_random_filename , max_length = 300)
    caption = models.TextField(max_length=500)
    created_at = models.DateTimeField(default=timezone.now)
    date_modified = models.DateTimeField(auto_now=True)
    # owner = models.ForeignKey(settings.AUTH_USER_MODEL,null=True,on_delete=models.SET_NULL)
    Store_phone_number = models.CharField(max_length=11, blank=True, validators=[validate_phone_number])
    hashtag = models.ForeignKey(Hashtag,null=True, blank=True, on_delete=models.SET_NULL , related_name='hashtag')
    # Store_location
    Store_page = models.CharField(max_length=50)
    # category = models.ForeignKey(category,null=True, blank=True, on_delete=models.SET_NULL , related_name='category')
    def __str__(self):
        return self.name