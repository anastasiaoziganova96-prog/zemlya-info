from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, LandPlot, Farm, News, RegistrationRequest
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("Профиль портала", {"fields": ("full_name","phone","region","role")}),)
admin.site.register([LandPlot, Farm, News, RegistrationRequest])
