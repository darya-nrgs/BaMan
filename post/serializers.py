from rest_framework import serializers
from .models import Post, Hashtag, Category
from user.serializers import SignupSerializer


class post_serializer(serializers.ModelSerializer):
    def get_owner(self, obj):
        return {
            "username": obj.owner.username,
            "email": obj.owner.email,
            "fname": obj.owner.fname, 
            "lname": obj.owner.lname, 
        }

    owner = serializers.SerializerMethodField("get_owner")
    like_count = serializers.IntegerField(source='total_likes', read_only=True)

    class Meta:
        model = Post
        fields = '__all__'
        read_only_fields = ['created_on', 'owner']
    def get_likes_count(self, post):
        return post.likes.count()
    

class hashtag_serializers(serializers.ModelSerializer):
    class Meta:
        model =Hashtag
        exclude = ('owner',)
        read_only_field = ['owner']


class category_serializers(serializers.ModelSerializer):
    image = serializers.ImageField(max_length=None, use_url=True)
    class Meta:
        model=Category
        fields='__all__'


