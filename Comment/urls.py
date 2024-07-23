from posixpath import basename
from django.urls import path, include
from .views import CommentViewSet , LikeViewSet
from rest_framework import routers

app_name = "Comment"

router = routers.SimpleRouter()
router.register('likes' ,LikeViewSet ,basename='likes')
router.register('comments',CommentViewSet,basename = "comments")

urlpatterns = [
    path("", include(router.urls)),
]
