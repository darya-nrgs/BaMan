from django.urls import path
from .views import GoogleLogin , OAuth2Client
app_name = "email_login"
urlpatterns = [
    path('rest-auth/google/', GoogleLogin.as_view(), name='google_login'),
    path('rest-auth/outh/', GoogleLogin.as_view(), name='google_oath'),
]
