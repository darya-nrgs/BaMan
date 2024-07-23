from .models import Phone_number 
from .serializers import phone_Serializer
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated ,IsAuthenticatedOrReadOnly ,AllowAny
from .permissions import IsOwnerOrReadOnly ,IsSuperUserOrReadOnly , IsSuperUserOrStaffReadOnly
from rest_framework.decorators import action
# Create your views here.
class Phone_views(ModelViewSet):
    queryset = Phone_number.objects.all()
    serializer_class = phone_Serializer

    def get_permissions(self):
        if self.action == 'list':
            permission_classes = [IsAuthenticated]
        elif self.action == 'create':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsOwnerOrReadOnly , IsSuperUserOrReadOnly]
        return [permission() for permission in permission_classes]