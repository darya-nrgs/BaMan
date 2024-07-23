from rest_framework import serializers
from .models import Like , Comment

class comment_Serializer(serializers.ModelSerializer):

    def get_owner(self ,obj):
        return {
            "username": obj.owner.username,
            "email": obj.owner.email,
            "fname": obj.owner.fname,
            "lname": obj.owner.lname,

        }
    owner = serializers.SerializerMethodField("get_owner")
    class Meta():
        model = Comment 
        fields = '__all__'
        read_only_fields = ['owner','u_date','p_date']

class commentUpdate_Serializer(serializers.ModelSerializer):

    def get_owner(self ,obj):
        return {
            "username": obj.owner.username,
            "email": obj.owner.email,
            "fname": obj.owner.fname,
            "lname": obj.owner.lname,

        }
    owner = serializers.SerializerMethodField("get_owner")
    class Meta():
        model = Comment 
        fields = '__all__'
        read_only_fields = ['post','owner','u_date','p_date']

# like serializer 
class like_Serializer(serializers.ModelSerializer):
    class Meta():
        model = Like 
        fields = '__all__'
        read_only_fields = ['owner',]
    
    def validate(self ,data):
        owner_id = self.context['request'].user.id
        post = data['post']

        like = Like.objects.filter(owner = owner_id ,post = post.id)
        if like.exists():
            raise serializers.ValidationError("this like with this user and post already exists")
        return data


# like Update serializer 
class likeUpdate_serializer(serializers.ModelSerializer):
    class Meta():
        model = Like 
        fields = '__all__'
        read_only_fields = ['owner','post']