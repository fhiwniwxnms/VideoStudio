from django.contrib.auth.models import User
from rest_framework.test import APITestCase

from .models import ServiceCategory, Service, Project


class ProjectAPITests(APITestCase):

    def setUp(self):
        # Создаём двух пользователей
        self.user1 = User.objects.create_user(
            username='user1',
            password='password123'
        )
        self.user2 = User.objects.create_user(
            username='user2',
            password='password123'
        )

        # Создаём категорию и услугу
        self.category = ServiceCategory.objects.create(
            name='Видеомонтаж'
        )
        self.service = Service.objects.create(
            name='Монтаж рекламного ролика',
            category=self.category,
            min_budget=5000,
            rush=True,
            max_days=3
        )

        self.url = '/api/projects/'

    def test_create_project_success(self):
        # Корректный POST создаёт заявку с правильным владельцем
        self.client.force_authenticate(user=self.user1)

        response = self.client.post(self.url, {
            'service': self.service.id,
            'title': 'Рекламный ролик',
            'budget': '5000.00'
        }, format='json')

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Project.objects.count(), 1)

        project = Project.objects.get()
        self.assertEqual(project.owner, self.user1)
        self.assertEqual(project.budget, 5000)

    def test_create_project_invalid_budget(self):
        # Бюджет ниже минимального не создаёт заявку
        self.client.force_authenticate(user=self.user1)

        response = self.client.post(self.url, {
            'service': self.service.id,
            'title': 'Слишком дешёвый проект',
            'budget': '4999.00'
        }, format='json')

        self.assertEqual(response.status_code, 400)
        self.assertIn('budget', response.data)
        self.assertEqual(Project.objects.count(), 0)

    def test_create_project_without_authentication(self):
        # Неавторизованный пользователь не может создать заявку
        response = self.client.post(self.url, {
            'service': self.service.id,
            'title': 'Анонимный проект',
            'budget': '6000.00'
        }, format='json')

        self.assertEqual(response.status_code, 403)
        self.assertEqual(Project.objects.count(), 0)

    def test_user_sees_only_own_projects(self):
        # Пользователь видит только свои заявки
        Project.objects.create(
            service=self.service,
            owner=self.user1,
            title='Проект первого пользователя',
            budget=6000
        )
        Project.objects.create(
            service=self.service,
            owner=self.user2,
            title='Проект второго пользователя',
            budget=7000
        )

        self.client.force_authenticate(user=self.user1)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(
            response.data[0]['title'],
            'Проект первого пользователя'
        )
        self.assertEqual(Project.objects.count(), 2)
