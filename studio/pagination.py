"""Настройки пагинации списка услуг"""

from rest_framework.pagination import PageNumberPagination


class ServicePagination(PageNumberPagination):
    """Разбивает список услуг на страницы по 10 объектов"""
    page_size = 10
