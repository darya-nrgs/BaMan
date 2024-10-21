from .models import Like , Comment
from post.models import Post
from post.serializers import post_serializer
from .serializers import likeUpdate_serializer , like_Serializer , commentUpdate_Serializer , comment_Serializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.status import HTTP_201_CREATED
from rest_framework.permissions import IsAuthenticated ,IsAuthenticatedOrReadOnly ,AllowAny
from .permissions import IsOwnerOrReadOnly ,IsSuperUserOrReadOnly , IsSuperUserOrStaffReadOnly
from rest_framework.filters import SearchFilter ,OrderingFilter
from rest_framework.decorators import action

# Create your views here.
class CommentViewSet(ModelViewSet): #CRUD
    queryset = Comment.objects.all()
    serializer_class = comment_Serializer 
    permission_classes = [ #glabaly
        IsAuthenticated,
        IsOwnerOrReadOnly,
    ]
    filter_backends = [OrderingFilter]
    ordering = ['-p_date']

    def perform_create(self ,serializer):
        return serializer.save(owner = self.request.user)

    def update(self ,request , pk=None):
        comment = get_object_or_404(Comment ,id = pk)
        self.check_object_permissions(request , comment)
        serializer = commentUpdate_Serializer(comment ,data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        comment = serializer.data
        return Response(comment)

    @action(detail=True)
    def get_comments(self ,request ,pk = None):
        post = get_object_or_404(Post ,pk = pk)
        comments = Comment.objects.filter(post = Post).order_by('-p_date')
        return Response( comment_Serializer(comments ,many = True).data )


class LikeViewSet(ModelViewSet):
    queryset = Like.objects.all()
    serializer_class = like_Serializer
    permission_classes = [
        IsAuthenticated,
        IsOwnerOrReadOnly,]

    def perform_create(self ,serializer):
        return serializer.save(owner = self.request.user)

    def create(self ,request , pk=None):
        serializer = self.get_serializer(data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(owner = self.request.user)
        post = serializer.instance.post
        # post_id = post.id
        # post = Post.objects.get(id = post_id)
        return Response(post_serializer(post).data , status=HTTP_201_CREATED)

    def update(self ,request , pk=None):
        like = get_object_or_404(Like ,id = pk)
        self.check_object_permissions(request , like)
        serializer = likeUpdate_serializer(like ,data = request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        like = serializer.data
        return Response(like)


    @action(detail=True)
    def get_like(self ,request ,pk = None):
        post = get_object_or_404(Post ,pk = pk)
        likes = Like.objects.filter(post = Post).order_by('-p_date')
        return Response( like_Serializer(likes ,many = True).data )