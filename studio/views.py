from rest_framework import viewsets
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend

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


class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'delete', 'head', 'options']

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user).order_by('id')