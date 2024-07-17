from .permissions import IsSuperUserOrStaffReadOnly , IsSuperUser

# class UserRegister(ModelViewSet):
#     queryset=Users.objects.all()
#     serializer_class = SignupSerializerAdmin
#     ordering_field = []
#     # permission_classes = (IsSuperUserOrStaffReadOnly,)
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from .models import Users
from .serializers import SignInSerializer, SignupSerializer, SignupSerializerAdmin
from django.contrib.auth import authenticate

class UserViewSet(viewsets.ModelViewSet):
    queryset = Users.objects.all()
    permission_classes = [AllowAny]

    def get_serializer_class(self):
        if self.request.user.is_superuser and self.action == 'create':
            return SignupSerializerAdmin
        return SignupSerializer

    @action(methods=['POST'], detail=False, permission_classes=[AllowAny])
    def signup(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(methods=['POST'], detail=False, permission_classes=[AllowAny])
    def signin(self, request):
        serializer = SignInSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']

        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key}, status=status.HTTP_200_OK)

    @action(methods=['GET'], detail=False, permission_classes=[IsAuthenticated])
    def me(self, request):
        serializer = SignupSerializer(request.user)
        return Response(serializer.data, status=status.HTTP_200_OK)