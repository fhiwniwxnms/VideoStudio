from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from import_export.admin import ImportExportModelAdmin

from .models import Service, ServiceCategory
from .resources import ServiceResource


@admin.register(Service)
class ServiceAdmin(ImportExportModelAdmin, SimpleHistoryAdmin):
    resource_class = ServiceResource
    search_fields = ['name']
    list_display = [
        'id',
        'name',
        'category',
        'min_budget',
        'rush',
        'archived',
    ]


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']