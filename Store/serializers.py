from rest_framework import serializers
from .models import Store
from user.models import Users

class store_serializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__' # Include all fields

    user = serializers.PrimaryKeyRelatedField(queryset=Users.objects.all(), required=False) 

    # Optional: To display the user's username instead of just ID
    # user = serializers.StringRelatedField(read_only=True) 

class storeUpdate_serializers(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = ['name', 'store_url' , 'phone_number']