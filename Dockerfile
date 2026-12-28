FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["sh", "-c", "python manage.py migrate && python manage.py shell -c \"from studio.models import Service; import subprocess; subprocess.run(['python', 'manage.py', 'loaddata', 'initial_data'], check=True) if not Service.objects.exists() else None\" && python manage.py runserver 0.0.0.0:8000"]