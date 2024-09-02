from django.contrib import admin
from .models import Users 

@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'fname', 'lname', 'is_active', 'is_superuser', 'date_joined')
    search_fields = ('username', 'email', 'fname', 'lname')
    list_filter = ('is_active', 'is_superuser')
    readonly_fields = ('created_at', 'updated_at', 'date_joined')
    ordering = ('-date_joined',)
