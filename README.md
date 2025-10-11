[![pipeline status](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/badges/main/pipeline.svg)](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/-/commits/main)

# Проект

    Учебный джанго-проект на Яндекс специализации.


# Настройка окружения

1. Склонируйте репозиторий:
    git clone <ссылка на репозиторий>
    cd <имя-папки-проекта>

2. Создайте виртуальное окружение:
    На Windows: python -m venv venv
    Linux / mac: python3 -m venv venv

3. Активируйте окружение:
    На Windows: venv\Scripts\Activate
    На Linux/Mac: source venv/bin/activate

4. Установите зависимости:

    Для разработки:
        pip install -r requirements/dev.txt

    Для тестов:
        pip install -r requirements/test.txt

    Для продакшена:
    pip install -r requirements/prod.txt


# Конфигурация

1. Переменные окружения:

    Скопируйте содержимое файла template.env в файл .env в корне проекта.
    При необходимости измените значения.
    

# Запуск сервера разработки
    python manage.py runserver