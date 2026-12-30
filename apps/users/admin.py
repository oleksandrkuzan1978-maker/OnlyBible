from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .forms import OnlyBibleUserCreationForm, OnlyBibleUserChangeForm
from .models import User

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    """Admin configuration for the custom User model."""
    model = User

    add_form = OnlyBibleUserCreationForm
    form = OnlyBibleUserChangeForm

    list_display = ('email', 'username', 'is_staff', 'is_superuser', 'is_active', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active')
    search_fields = ('email', 'username')
    ordering = ('email',)
    readonly_fields = ("last_login", "date_joined",)

    fieldsets = (
        (None, {'fields': ('email', 'password',),}),
            ("Personal information", {"fields": ("username",),}),
        ("Permissions", {"fields": ("is_staff", "is_superuser", "is_active", "groups", "user_permissions",),}),
            ("Important dates", {"fields": ("last_login", "date_joined",),})
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', "username", 'password1', 'password2',),
        }),
    )