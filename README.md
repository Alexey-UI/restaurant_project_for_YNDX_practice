# Учебный джанго-проект на Яндекс специализации

[![CI pipeline](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/badges/main/pipeline.svg?key_text=CI%20Pipeline&style=flat-square)](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/-/commits/main)

## Требования к окружению

```text
Python: 3.10 или выше
Django: автоматически установится из зависимостей
pip: актуальная версия
ОС: Linux / macOS (рекомендуется), Windows поддерживается
```

## Настройка окружения

### Склонируйте репозиторий

```bash
git clone <ссылка-на-репозиторий>

cd <имя-папки-проекта>
```

### Создайте виртуальное окружение

На Windows:

```bash
python -m venv venv
```

На Linux / macOS:

```bash
python3 -m venv venv
```

### Активируйте окружение

На Windows:

```bash
venv\Scripts\Activate
```

На Linux / macOS:

```bash
source venv/bin/activate
```

### Установите зависимости

Для разработки:

```bash
pip install -r requirements/dev.txt
```

Для тестов:

```bash
pip install -r requirements/test.txt
```

Для продакшена:

```bash
pip install -r requirements/prod.txt
```

## Конфигурация

Скопируйте шаблон файла окружения:

```bash
cp template.env .env
```

Отредактируйте .env при необходимости.

## Запуск сервера разработки

```bash
python manage.py runserver
```

После запуска проект будет доступен по адресу <http://127.0.0.1:8000/>

## Создание суперпользователя и работа с админкой

### Создайте суперпользователя:

```bash
python manage.py createsuperuser
```

### Запустите сервер разработки (если ещё не запущен):

```bash
python manage.py runserver
```

### Перейдите по адресу <http://127.0.0.1:8000/admin/>

```text
Введите логин и пароль суперпользователя, чтобы попасть в админку.
```

## ER-диаграмма базы данных

![ER-диаграмма](ER.jpg)
