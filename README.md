# Студия видеомонтажа

Веб-приложение для студии видеомонтажа. Позволяет просматривать и фильтровать услуги, а также создавать и просматривать заявки на выполнение проектов.

## Технологии

- Python
- Django
- Django REST Framework
- SQLite
- django-filter
- django-import-export
- django-simple-history

## Установка и запуск

1. Клонировать репозиторий:
   ```bash
   git clone https://github.com/fhiwniwxnms/VideoStudio.git
   cd VideoStudio
   ```

2. Создать и активировать виртуальное окружение:
   ```bash
   python -m venv .venv
   ```

3. Установить зависимости:
   ```bash
   pip install -r requirements.txt
   ```

4. Выполнить миграции:
   ```bash
   python manage.py migrate
   ```

5. Запустить сервер:
   ```bash
   python manage.py runserver
   ```

## Проверка кода

Для статического анализа используется Pylint с плагином pylint-django.

Запуск проверки:

```bash
pylint config studio
```

Проверяются Python-файлы приложений `config/` и `studio/`, включая модели, представления, сериализаторы, фильтры, тесты, настройки административной панели и конфигурацию проекта.

Миграции, файл `manage.py` и скомпилированные Python-файлы исключены из проверки.

Минимально допустимая оценка Pylint — **9/10**. Настройки проверки находятся в `.pylintrc`.

## Автоматические тесты

Запуск тестов приложения:

```bash
python manage.py test studio
```