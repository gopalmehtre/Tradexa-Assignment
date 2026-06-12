from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Post


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'user_id', 'short_text', 'created_at', 'updated_at')
    list_filter = ('created_at',)
    search_fields = ('text',)
    readonly_fields = ('created_at', 'updated_at')

    def short_text(self, obj):
        return obj.text[:60] + ('…' if len(obj.text) > 60 else '')
    short_text.short_description = 'Text'
