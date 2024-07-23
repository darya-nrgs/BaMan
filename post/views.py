from .models import Hashtag , Post , Category 
from .serializers import post_serializer  , category_serializers , hashtag_serializers
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated ,IsAuthenticatedOrReadOnly ,AllowAny
from .permissions import IsOwnerOrReadOnly ,IsSuperUserOrReadOnly , IsSuperUserOrStaffReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter
from rest_framework.decorators import action

#.list(), .retrieve(), .create(), .update()
class post_views(ModelViewSet):
    queryset=Post.objects.all()
    serializer_class = post_serializer
    filter_backends = [SearchFilter , DjangoFilterBackend]
    search_fields = ['title','caption','category__title','hashtag__title']

    def perform_create(self, serializer_class):
        serializer_class.save(owner=self.request.user)

    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [AllowAny]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsOwnerOrReadOnly]
        return [permission() for permission in permission_classes]


class hashtag_views(ModelViewSet):
    queryset = Hashtag.objects.all()
    serializer_class=hashtag_serializers
    search_fields = ["title"]
    
    def perform_create(self, serializer_class):
        serializer_class.save(owner=self.request.user)

    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [AllowAny]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsOwnerOrReadOnly ]
        return [permission() for permission in permission_classes]


class category_views(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = category_serializers
    search_fields = ["title"]

    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [AllowAny]
        elif self.action == 'create':
            permission_classes = [IsSuperUserOrReadOnly]
        else:
            permission_classes = [IsOwnerOrReadOnly , IsSuperUserOrReadOnly]
        return [permission() for permission in permission_classes]
