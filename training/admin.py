from django.contrib import admin
from .models import ModuleProgress

@admin.register(ModuleProgress)
class ModuleProgressAdmin(admin.ModelAdmin):
    list_display = ("user", "slug", "completed_at")
    search_fields = ("user__username", "slug")
