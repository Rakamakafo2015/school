# Используем официальный образ Python
FROM python:3.11-slim-bookworm

# Устанавливаем рабочую директорию в контейнере
WORKDIR /app

# Устанавливаем зависимости для PostgreSQL (psycopg2) и Django
# 'gcc' и 'python3-dev' нужны для сборки psycopg2
# 'postgresql-client' для утилит, таких как pg_isready
RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    libpq-dev \
    postgresql-client \
    --no-install-recommends && \
    rm -rf /var/lib/apt/lists/*

# Копируем файл зависимостей
COPY requirements.txt .

# Устанавливаем Python-зависимости
RUN pip install --no-cache-dir -r requirements.txt

# Копируем остальной код проекта в контейнер
COPY . .

# Открываем порт 8000
EXPOSE 8000

# Команда для запуска Django-сервера (переопределяется в docker-compose.yml)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]