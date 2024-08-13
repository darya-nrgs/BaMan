from django.contrib import admin
from django.urls import path , include
from rest_framework import permissions
from dj_rest_auth.views import PasswordResetConfirmView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",include("user.urls")),
    path('p/',include("post.urls")),
    path('phone/',include("PhoneNumber.urls")),
    path('comment/',include("Comment.urls")),
    path('', include('email_login.urls')),
    path('ul/rest-auth/', include('dj_rest_auth.urls')),
    path('ul/rest-auth/registration/', include('dj_rest_auth.registration.urls')),
    path('ul/rest-auth/password/reset/confirm/<uidb64>/<token>/', PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "docs/",
        SpectacularSwaggerView.as_view(
            template_name="swagger-ui.html", url_name="schema"
        ),
        name="swagger-ui",
    ),
]
