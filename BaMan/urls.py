from django.contrib import admin
from django.urls import path , include
from rest_framework import permissions
from dj_rest_auth.views import PasswordResetConfirmView
# from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView)



urlpatterns = [
    path('admin/', admin.site.urls),
    path("",include("user.urls")),
    path('p/',include("post.urls")),
    path('phone/',include("PhoneNumber.urls")),
    path('comment/',include("Comment.urls")),
    # path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('ul/rest-auth/', include('dj_rest_auth.urls')),
    path('ul/rest-auth/registration/', include('dj_rest_auth.registration.urls')),
    path('ul/rest-auth/password/reset/confirm/<uidb64>/<token>/', PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    # path('account/', include('allauth.urls')),
]
