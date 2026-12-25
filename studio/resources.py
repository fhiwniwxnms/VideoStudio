from import_export import resources, fields, widgets
from .models import Service


class IntegerExportWidget(widgets.IntegerWidget):
    def render(self, value, obj=None, **kwargs):
        if value is None:
            return None
        return int(value)

class ServiceResource(resources.ModelResource):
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

    class Meta:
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

    def get_export_queryset(self, request):
        queryset = super().get_export_queryset(request)
        return queryset.order_by('category__name', 'name', 'id')

    def dehydrate_category(self, service):
        return service.category.name

    def dehydrate_min_budget(self, service):
        return service.min_budget

    def dehydrate_rush(self, service):
        return 'Да' if service.rush else 'Нет'

    def dehydrate_archived(self, service):
        return 'В архиве' if service.archived else 'Активна'
