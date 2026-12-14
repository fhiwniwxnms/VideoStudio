from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import viewsets, status

from .models import Service, Project
from .serializers import ServiceSerializer, ProjectSerializer
from .pagination import ServicePagination
from .filters import ServiceFilter


class ServiceViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Service.objects.all().order_by('name', 'id')
    serializer_class = ServiceSerializer
    permission_classes = [AllowAny]
    pagination_class = ServicePagination
    filterset_class = ServiceFilter
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['name']
    @action(methods=['GET'], detail=False)
    def rush(self, request):
        # Услуги срочного монтажа
        services = Service.objects.filter(
            rush=True
        ).order_by('name', 'id')

        serializer = self.get_serializer(services, many=True)
        return Response(serializer.data)
    @action(
        methods=['POST'],
        detail=True,
        url_path='create-projects',
        permission_classes=[IsAuthenticated]
    )
    def create_projects(self, request, pk=None):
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


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'delete', 'head', 'options']

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user).order_by('id')