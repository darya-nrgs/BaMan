from django.urls import path, include
from .views import  Phone_views
from rest_framework import routers

app_name = "PhoneNumber"


router = routers.SimpleRouter()
router.register(r'phone',Phone_views, basename = "Phone"),

urlpatterns = [
    path("", include(router.urls)),

]