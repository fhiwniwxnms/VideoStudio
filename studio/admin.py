from django.contrib import admin
from simple_history.admin import SimpleHistoryAdmin
from import_export.admin import ImportExportModelAdmin

from .models import Service, ServiceCategory
from .resources import ServiceResource


class ServiceInline(admin.TabularInline):
    model = Service
    extra = 1


@admin.register(Service)
class ServiceAdmin(ImportExportModelAdmin, SimpleHistoryAdmin):
    resource_class = ServiceResource

    list_display = [
        'id',
        'name',
        'category',
        'min_budget',
        'rush',
        'max_days',
        'archived',
        'service_status',
    ]

    search_fields = ['name']

    list_filter = [
        'category',
        'rush',
        'archived',
    ]

    fieldsets = [
        ('Основная информация', {
            'fields': ('name', 'category')
        }),
        ('Стоимость и сроки', {
            'fields': ('min_budget', 'max_days')
        }),
        ('Дополнительные параметры', {
            'fields': ('rush', 'archived')
        }),
    ]

    @admin.display(description='Service status')
    def service_status(self, obj):
        if obj.archived:
            return 'В архиве'
        return 'Активна'


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']
    inlines = [ServiceInline]