from rest_framework import serializers
from .models import Phone_number

class phone_Serializer(serializers.ModelSerializer):
    class Meta:
        model = Phone_number
        exclude = ('owner',)#doesn't show it 
        read_only_field = ('owner',)