from django.contrib import admin
from .models import Store

@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = ('name', 'store_url', 'owner', 'post_count')
    search_fields = ('name', 'store_url', 'owner__username')
    list_filter = ('owner',)
    ordering = ('name',)