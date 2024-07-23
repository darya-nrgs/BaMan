from django.urls import path, include
from .views import  category_views , post_views , hashtag_views
from rest_framework import routers

app_name = "post"


router = routers.SimpleRouter()
router.register(r'category',category_views, basename = "category"),
router.register(r'post',post_views, basename = "post"),
router.register(r'hashtag',hashtag_views, basename = "hashtag"),
# router.register(r'Phone',Phone_views, basename = "Phone"),

urlpatterns = [
    path("", include(router.urls)),

]