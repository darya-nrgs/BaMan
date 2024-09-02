from django.contrib import admin
from .models import Post, Category, Hashtag

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'category', 'price', 'currency', 'created_on')
    search_fields = ('title', 'owner__username', 'category__title', 'hashtag__title')
    list_filter = ('category', 'currency')
    readonly_fields = ('created_on',)
    ordering = ('-created_on',)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'Subcategory')
    search_fields = ('title',)
    list_filter = ('Subcategory',)

@admin.register(Hashtag)
class HashtagAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner')
    search_fields = ('title', 'owner__username')
