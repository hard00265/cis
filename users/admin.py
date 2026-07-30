from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Doctor


class DoctorInline(admin.StackedInline):
    model = Doctor
    can_delete = False
    verbose_name_plural = "Role Profile"
    fields = ("role", "name", "specialization", "phone", "is_active")


class UserAdmin(BaseUserAdmin):
    inlines = (DoctorInline,)


admin.site.unregister(User)
admin.site.register(User, UserAdmin)
admin.site.register(Doctor)
