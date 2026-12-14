from import_export import resources, fields
from .models import Service


class ServiceResource(resources.ModelResource):

    category = fields.Field(
        column_name='Направление'
    )

    min_budget = fields.Field(
        column_name='Минимальный бюджет'
    )

    class Meta:
        model = Service
        fields = (
            'id',
            'name',
            'category',
            'min_budget',
        )
        export_order = (
            'id',
            'name',
            'category',
            'min_budget',
        )

    def get_export_queryset(self, request):
        queryset = super().get_export_queryset(request)
        return queryset.order_by('category__name', 'name', 'id')

    def dehydrate_category(self, service):
        return service.category.name

    def dehydrate_min_budget(self, service):
        return f'{service.min_budget} руб.'