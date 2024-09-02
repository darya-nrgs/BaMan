from django.contrib import admin
from .models import Phone_number

@admin.register(Phone_number)
class PhoneNumberAdmin(admin.ModelAdmin):
    list_display = ('phonenumber', 'owner')
    search_fields = ('phonenumber', 'owner__username')
    readonly_fields = ('phonenumber',)
    ordering = ('phonenumber',)
