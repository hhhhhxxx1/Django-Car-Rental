# Система управления автопрокатом

Автор: Хэ Хунси
Группа: ПРИ223

## Описание проекта

Веб-приложение для управления автопрокатом,
разработанное с использованием Django.

## Основные функции

- Авторизация пользователей.
- Разграничение прав доступа.
- Просмотр списка автомобилей.
- Поиск автомобилей.
- Просмотр информации об автомобиле.
- Добавление, редактирование и удаление автомобилей администратором.
- REST API для работы с данными.
- Пагинация списка автомобилей.

## Используемые технологии

- Python
- Django
- Django REST Framework
- SQLite
- HTML
- CSS
- Git и GitHub

## Установка и запуск

Установка зависимостей:

```bash
python -m pip install -r requirements.txt
```

Настройка секретного ключа в PowerShell:

```powershell
$env:DJANGO_SECRET_KEY = python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Выполнение миграций:

```bash
python manage.py migrate
```

Создание администратора:

```bash
python manage.py createsuperuser
```

Запуск сервера:

```bash
python manage.py runserver
```

Адрес приложения: http://127.0.0.1:8000/

## Безопасность

Секретный ключ хранится в переменной окружения.
Файл базы данных исключён из репозитория
с помощью .gitignore.
