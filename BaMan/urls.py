"""
URL configuration for BaMan project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path , include
from rest_framework import permissions
from dj_rest_auth.views import PasswordResetConfirmView
# from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView)



urlpatterns = [
    path('admin/', admin.site.urls),
    path("",include("user.urls")),
    # path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('signup/rest-auth/', include('dj_rest_auth.urls')),
    path('signup/rest-auth/registration/', include('dj_rest_auth.registration.urls')),
    path('signup/rest-auth/password/reset/confirm/<uidb64>/<token>/', PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    # path('account/', include('allauth.urls')),
    # path('post/',include("post.urls")),
]
