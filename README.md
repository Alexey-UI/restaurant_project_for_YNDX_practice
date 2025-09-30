[![pipeline status](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/badges/main/pipeline.svg)](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/-/commits/main)


Инструкция по запуску проекта в dev-режиме.


1. Склонируйте репозиторий:
    git clone *ссылка на репозиторий*

2. Создайте виртуальное окружение:
    python -m venv venv

3. Активируйте окружение:
    На винде: venv\Scripts\Activate
    На линукс: source venv/bin/activate

4. Установите зависимости:
    pip install -r requirements/prod.txt

    Для разработки:
        pip install -r requirements/dev.txt

    Для тестов:
        pip install -r requirements/test.txt

5. Переменные окружения:
    Создайте файл .env в корне проекта.
    Скопируйте файл template.env в .env
    При необходимости измените значения
    
6. Запустите сервер разработки:
    python manage.py runserver