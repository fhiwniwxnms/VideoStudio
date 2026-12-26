"""Настройки административной панели студии видеомонтажа"""

from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from simple_history.admin import SimpleHistoryAdmin

from .models import Project, Service, ServiceCategory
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

    def get_export_queryset(self, request):
        """Возвращает услуги для экспорта, отсортированные по категории и названию"""
        queryset = super().get_export_queryset(request)
        return queryset.order_by('category__name', 'name', 'id')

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


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Настройки управления заявками в административной панели"""

    list_display = ['id', 'title', 'owner', 'service', 'budget']
    search_fields = ['title', 'owner__username', 'service__name']
    list_filter = ['service']
