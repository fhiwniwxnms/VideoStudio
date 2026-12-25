"""Модели данных студии видеомонтажа"""

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from simple_history.models import HistoricalRecords


class ServiceCategory(models.Model):
    """Категория услуг видеомонтажа"""

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Service(models.Model):
    """Услуга, которую предоставляет студия"""

    name = models.CharField(max_length=150)
    category = models.ForeignKey(
        ServiceCategory,
        on_delete=models.CASCADE,
        related_name='services'
    )
    min_budget = models.DecimalField(max_digits=10, decimal_places=2)

    rush = models.BooleanField(default=False)
    max_days = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1)]
    )
    archived = models.BooleanField(default=False)

    history = HistoricalRecords()

    def __str__(self):
        return self.name

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(max_days__gte=1),
                name='service_max_days_at_least_one'
            )
        ]


class Project(models.Model):
    """Заявка клиента на выполнение услуги"""

    service = models.ForeignKey(
        Service,
        on_delete=models.CASCADE,
        related_name='projects'
    )
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='projects'
    )
    title = models.CharField(max_length=200)
    budget = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.title
