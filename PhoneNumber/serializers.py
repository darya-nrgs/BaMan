from rest_framework import serializers
from .models import Phone_number

class phone_Serializer(serializers.ModelSerializer):
    class Meta:
        model = Phone_number
        fields= '__all__'