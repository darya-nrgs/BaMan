from django.urls import path, include
from .views import UserViewSet
from rest_framework import routers

app_name = "user"


router = routers.SimpleRouter()
router.register('signup',UserViewSet, basename = "UserList"),

urlpatterns = [
    path("", include(router.urls)),

]

