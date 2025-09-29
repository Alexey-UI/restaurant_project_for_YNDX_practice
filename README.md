Инструкция по запуску проекта в dev-режиме.


1. Склонируйте репозиторий:
    git clone *ссылка*

2. Создайте виртуальное окружение:
    python -m venv venv

3. Активируйте окружение:
    На винде: venv\Scripts\Activate
    На линукс: source venv/bin/activate

4. Установите зависимости:
    pip install -r requirements.txt

5. Переменные окружения:
    Скопируйте файл template.env в .env и при необходимости измените значения

6. Запустите сервер разработки:
    python manage.py runserver

Важно: в setting.py должно быть DEBUG = True

