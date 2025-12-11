from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    
    fieldsets = UserAdmin.fieldsets + (
        ('Trading Profile', {'fields': ('balance', 'avatar', 'followers_count')}),
    )
    
    list_display = ['username', 'email', 'balance', 'is_staff']

admin.site.register(User, CustomUserAdmin)