import django_filters
from .models import Service


class ServiceFilter(django_filters.FilterSet):
    category = django_filters.NumberFilter(
        field_name='category'
    )

    min_budget = django_filters.NumberFilter(
        field_name='min_budget',
        lookup_expr='gte'
    )

    rush = django_filters.BooleanFilter(
        field_name='rush'
    )

    max_days = django_filters.NumberFilter(
        field_name='max_days',
        lookup_expr='lte'
    )

    archived = django_filters.BooleanFilter(
        field_name='archived'
    )

    class Meta:
        model = Service
        fields = [
            'category',
            'min_budget',
            'rush',
            'max_days',
            'archived',
        ]