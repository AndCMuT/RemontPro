from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Order, Service, User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (  # pyright: ignore
        ("Дополнительные данные", {"fields": ("full_name", "phone")}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Дополнительные данные", {"fields": ("full_name", "phone")})
    )


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "service",
        "user",
        "status",
    )
    list_display_links = ("id", "service")
    list_filter = ("status", "service")
    list_editable = ("status",)
    ordering = ("-id",)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("name",)
