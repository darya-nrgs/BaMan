from django.contrib import admin
from .models import Comment, Like

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('owner', 'post', 'content', 'p_date', 'u_date', 'active', 'email', 'Phone_number')
    search_fields = ('owner__username', 'post__title', 'content', 'email')
    list_filter = ('active', 'p_date', 'u_date')
    readonly_fields = ('p_date', 'u_date')
    ordering = ('-p_date',)

@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ('owner', 'post', 'like')
    search_fields = ('owner__username', 'post__title')
    list_filter = ('like',)
    ordering = ('-post',)

