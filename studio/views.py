"""Представления API студии видеомонтажа"""

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.filters import SearchFilter
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from .filters import ServiceFilter
from .models import Project, Service
from .pagination import ServicePagination
from .serializers import ProjectSerializer, ServiceSerializer


# pylint: disable=too-many-ancestors
class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    """Представление для получения и поиска услуг"""

    queryset = Service.objects.all().order_by('name', 'id')
    serializer_class = ServiceSerializer
    permission_classes = [AllowAny]
    pagination_class = ServicePagination
    filterset_class = ServiceFilter
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['name']

    @action(methods=['GET'], detail=False)
    def rush(self, request):
        """Возвращает список услуг срочного монтажа"""
        services = Service.objects.filter(
            rush=True
        ).order_by('name', 'id')

        serializer = self.get_serializer(services, many=True)
        return Response(serializer.data)

    @action(
        methods=['GET'],
        detail=False,
        url_path=r'category/(?P<category_id>\d+)'
    )
    def by_category(self, request, category_id=None):
        """Возвращает услуги выбранного направления"""
        services = Service.objects.filter(
            category_id=category_id
        ).order_by('name', 'id')

        serializer = self.get_serializer(services, many=True)
        return Response(serializer.data)

    @action(
        methods=['POST'],
        detail=True,
        url_path='create-projects',
        permission_classes=[IsAuthenticated]
    )
    # pylint: disable=unused-argument
    def create_projects(self, request, pk=None):
        """Создаёт заявку на выбранную услугу"""
        service = self.get_object()

        data = {
            **request.data,
            'service': service.id
        }

        serializer = ProjectSerializer(
            data=data,
            context={'request': request}
        )

        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )


# pylint: disable=too-many-ancestors
class ProjectViewSet(viewsets.ModelViewSet):
    """Представление для работы с заявками пользователей"""

    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'delete', 'head', 'options']

    def get_queryset(self):
        """Возвращает заявки текущего пользователя с возможностью фильтрации"""
        queryset = Project.objects.filter(
            owner=self.request.user
        ).order_by('id')

        service_id = self.request.query_params.get('service')

        if service_id:
            queryset = queryset.filter(service_id=service_id)

        return queryset
