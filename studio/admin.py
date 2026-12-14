from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin

from .models import Service, ServiceCategory


@admin.register(Service)
class ServiceAdmin(SimpleHistoryAdmin):
    list_display = ['id', 'name', 'category', 'min_budget', 'rush', 'archived']


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']