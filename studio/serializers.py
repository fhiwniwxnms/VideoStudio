from rest_framework import serializers
from .models import Service, Project


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = '__all__'



class ProjectSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(
        source='owner.username',
        label='Владелец'
    )

    class Meta:
        model = Project
        fields = ['id', 'service', 'owner', 'title', 'budget']
        read_only_fields = ['id', 'owner']
        extra_kwargs = {
            'service': {'label': 'Услуга'},
            'title': {'label': 'Название проекта'},
            'budget': {'label': 'Бюджет (руб.)'},
        }

    def validate(self, attrs):
        service = attrs['service']
        budget = attrs['budget']

        # Правило 1. Бюджет не должен быть меньше минимального
        if budget < service.min_budget:
            raise serializers.ValidationError({
                'budget': f'Минимальный бюджет для этой услуги: {service.min_budget}'
            })

        # Правило 2. Срок выполнения должен быть не меньше одного дня
        if service.max_days < 1:
            raise serializers.ValidationError({
                'service': 'Нельзя создать проект: срок выполнения услуги должен быть не меньше одного дня.'
            })

        # Правило 3. Нельзя создавать проект на архивную услугу
        if service.archived:
            raise serializers.ValidationError({
                'service': 'Нельзя создать проект на архивную услугу.'
            })

        return attrs

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)