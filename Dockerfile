FROM python:3.14-slim

# Настройки Python
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_LINK_MODE=copy

WORKDIR /app

# Установка uv
RUN apt-get update && apt-get install -y --no-install-recommends \
        curl \
    && curl -LsSf https://astral.sh/uv/install.sh | sh \
    && mv /root/.local/bin/uv /usr/local/bin/uv \
    && apt-get purge -y curl \
    && apt-get autoremove -y \
    && rm -rf /var/lib/apt/lists/*

# Копируем файлы зависимостей
COPY pyproject.toml uv.lock* ./

# Устанавливаем зависимости
RUN uv sync --frozen --no-dev

# Копируем проект
COPY . .

EXPOSE 8000

# Запуск Gunicorn
CMD ["uv", "run", "gunicorn", "config.wsgi"]
