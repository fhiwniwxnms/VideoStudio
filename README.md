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
- Docker

## Локальная установка и запуск

1. Клонировать репозиторий:

```bash
git clone https://github.com/fhiwniwxnms/VideoStudio.git
cd VideoStudio
```

2. Создать виртуальное окружение:

```powershell
python -m venv .venv
```

3. Активировать виртуальное окружение (Windows PowerShell):

```powershell
.venv\Scripts\Activate.ps1
```

4. Установить зависимости:

```bash
pip install -r requirements.txt
```

5. Выполнить миграции:

```bash
python manage.py migrate
```

6. Запустить сервер:

```bash
python manage.py runserver
```

Приложение будет доступно по адресу http://127.0.0.1:8000/.

## Запуск в Docker

Для запуска необходимы Docker и Docker Compose.

1. Собрать Docker-образ:

```bash
docker compose build
```

2. Запустить контейнер:

```bash
docker compose up
```

При запуске контейнера миграции базы данных выполняются автоматически. Приложение будет доступно по адресу http://localhost:8000/.

Для запуска в фоновом режиме:

```bash
docker compose up -d
```

Для просмотра логов:

```bash
docker compose logs -f web
```

Для остановки контейнера:

```bash
docker compose down
```

База данных SQLite хранится в файле `db.sqlite3` в корне проекта и подключается к контейнеру через volume.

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