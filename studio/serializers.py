"""Сериализаторы услуг и заявок студии видеомонтажа"""

from rest_framework import serializers

from .models import Project, Service


class ServiceSerializer(serializers.ModelSerializer):
    """Сериализатор для получения данных об услугах"""

    class Meta:
        """Настройки сериализации услуг"""

        model = Service
        fields = '__all__'


class ProjectSerializer(serializers.ModelSerializer):
    """Сериализатор для создания и получения заявок на проекты"""

    owner = serializers.ReadOnlyField(
        source='owner.username',
        label='Владелец'
    )

    class Meta:
        """Настройки сериализации заявок"""

        model = Project
        fields = ['id', 'service', 'owner', 'title', 'budget']
        read_only_fields = ['id', 'owner']
        extra_kwargs = {
            'service': {'label': 'Услуга'},
            'title': {'label': 'Название проекта'},
            'budget': {'label': 'Бюджет (руб.)'},
        }

    def validate(self, attrs):
        """Проверяет бизнес-правила перед созданием заявки"""
        service = attrs['service']
        budget = attrs['budget']

        # Правило 1. Бюджет не должен быть меньше минимального
        if budget < service.min_budget:
            raise serializers.ValidationError({
                'budget': (
                    f'Минимальный бюджет для этой услуги: '
                    f'{service.min_budget}'
                )
            })

        # Правило 2. Срок выполнения должен быть не меньше одного дня
        if service.max_days < 1:
            raise serializers.ValidationError({
                'service': (
                    'Нельзя создать проект: срок выполнения услуги '
                    'должен быть не меньше одного дня.'
                )
            })

        # Правило 3. Нельзя создавать проект на архивную услугу
        if service.archived:
            raise serializers.ValidationError({
                'service': 'Нельзя создать проект на архивную услугу.'
            })

        return attrs

    def create(self, validated_data):
        """Создаёт заявку и назначает владельцем текущего пользователя"""
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)
