from django.db import models
from user.models import Users
from post.models import Post
from django.utils import timezone
from PhoneNumber.models import Phone_number
# Create your models here.

class Comment(models.Model):
    owner = models.ForeignKey(Users ,on_delete = models.CASCADE,related_name='comment_owner')
    post = models.ForeignKey(Post ,on_delete = models.CASCADE ,related_name='comment_post')
    content = models.TextField()
    p_date = models.DateTimeField(editable=False ,null = True)
    u_date = models.DateTimeField(null = True)
    active = models.BooleanField(default=False)
    email = models.EmailField(null= False)
    Phone_number = models.ForeignKey(Phone_number , on_delete=models.CASCADE, related_name='comment_PhoneNumber' , default='09456432345')

    def save(self, *args, **kwargs):
        if not self.id:
            self.p_date = timezone.now()
        self.u_date = timezone.now()
        return super(Comment, self).save(*args, **kwargs)


class Like(models.Model):
    owner = models.ForeignKey(Users ,on_delete = models.CASCADE,related_name='owner_likes',blank=True)
    post = models.ForeignKey( Post ,on_delete = models.CASCADE ,related_name='likes' )
    like = models.BooleanField(default=True)