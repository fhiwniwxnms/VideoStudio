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

        if budget < service.min_budget:
            raise serializers.ValidationError({
                'budget': f'Минимальный бюджет для этой услуги: {service.min_budget}'
            })

        return attrs

    def create(self, validated_data):
        validated_data['owner'] = self.context['request'].user
        return super().create(validated_data)