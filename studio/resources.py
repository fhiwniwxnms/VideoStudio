"""Ресурсы для экспорта данных услуг"""

from import_export import fields, resources, widgets

from .models import Service


class IntegerExportWidget(widgets.IntegerWidget):
    """Виджет для экспорта целочисленных значений"""

    def render(self, value, obj=None, **kwargs):
        """Преобразует значение в целое число"""
        if value is None:
            return None
        return int(value)


class ServiceResource(resources.ModelResource):
    """Ресурс для экспорта услуг студии"""

    id = fields.Field(
        attribute='id',
        column_name='ID',
        widget=IntegerExportWidget()
    )

    name = fields.Field(
        attribute='name',
        column_name='Название услуги'
    )

    category = fields.Field(
        attribute='category',
        column_name='Направление'
    )

    min_budget = fields.Field(
        attribute='min_budget',
        column_name='Минимальный бюджет, руб.'
    )

    rush = fields.Field(
        attribute='rush',
        column_name='Срочное выполнение'
    )

    max_days = fields.Field(
        attribute='max_days',
        column_name='Максимальный срок, дней',
        widget=IntegerExportWidget()
    )

    archived = fields.Field(
        attribute='archived',
        column_name='Статус'
    )

    # pylint: disable=too-few-public-methods
    class Meta:
        """Настройки экспорта услуг"""

        model = Service
        fields = (
            'id',
            'name',
            'category',
            'min_budget',
            'rush',
            'max_days',
            'archived',
        )
        export_order = (
            'id',
            'name',
            'category',
            'min_budget',
            'rush',
            'max_days',
            'archived',
        )

    def get_queryset(self):
        """Возвращает услуги, отсортированные по категории и названию."""
        queryset = super().get_queryset()
        return queryset.order_by('category__name', 'name', 'id')

    def dehydrate_category(self, service):
        """Возвращает название категории услуги"""
        return service.category.name

    def dehydrate_min_budget(self, service):
        """Возвращает минимальный бюджет услуги"""
        return service.min_budget

    def dehydrate_rush(self, service):
        """Преобразует признак срочности в текст"""
        return 'Да' if service.rush else 'Нет'

    def dehydrate_archived(self, service):
        """Преобразует статус архивации в текст"""
        return 'В архиве' if service.archived else 'Активна'
