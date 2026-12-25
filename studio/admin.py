"""Настройки административной панели студии видеомонтажа"""

from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from simple_history.admin import SimpleHistoryAdmin

from .models import Service, ServiceCategory
from .resources import ServiceResource


class ServiceInline(admin.TabularInline):
    """Встроенное редактирование услуг внутри категории"""

    model = Service
    extra = 1


# pylint: disable=too-many-ancestors
@admin.register(Service)
class ServiceAdmin(ImportExportModelAdmin, SimpleHistoryAdmin):
    """Настройки управления услугами в административной панели"""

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
        """Возвращает текстовый статус услуги"""
        if obj.archived:
            return 'В архиве'
        return 'Активна'


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    """Настройки управления категориями услуг"""

    list_display = ['id', 'name']
    search_fields = ['name']
    inlines = [ServiceInline]
