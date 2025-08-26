# Wallet API

Тестовое задание: API для кошелька на FastAPI с использованием PostgreSQL, SQLAlchemy и Alembic.  
Проект включает Docker, миграции, тесты на pytest и CI с линтерами.  

---

## Запуск проекта


### 1. Настроить окружение
Создай файл `.env` на основе шаблона .env.example


### 2. Запуск через Docker Compose
```bash
docker-compose up --build
```

Приложение будет доступно по адресу:  
👉 http://localhost:8000/docs (Swagger UI)

---

## Миграции (Alembic)

Создать новую миграцию:
```bash
alembic revision --autogenerate -m "описание изменений"
```

Применить миграции:
```bash
alembic upgrade head
```

---

## Тестирование

Для тестов используется отдельный `docker-compose` (см. `tests/docker-compose.yml`).

1. Запусти тестовую БД:
```bash
docker-compose -f tests/docker-compose.yml up -d
```

2. Прогон тестов:
```bash
pytest
```

---

##  Линтеры и типизация

Форматирование (Black):
```bash
black app tests
```

Проверка стиля (Flake8):
```bash
flake8 app tests
```

Статическая типизация (Mypy):
```bash
mypy app
```

---

##  CI/CD

Проект настроен на GitHub Actions:  
- Проверка кода линтерами (black, flake8, mypy)  
- Прогон тестов с тестовой БД  

