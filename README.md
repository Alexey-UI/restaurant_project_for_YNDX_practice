# Учебный джанго-проект на Яндекс специализации

[![CI pipeline](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/badges/main/pipeline.svg?key_text=CI%20Pipeline&style=flat-square)](https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474/-/commits/main)

## Описание

```text
Магазин продуктов, в перспективе лучший магазин грузинских сладостей
```

## Требования к окружению

- [Python](https://www.python.org/downloads/) — версия 3.10 или выше  
- [Git](https://git-scm.com/downloads)  
- [GNU_gettext](https://mlocati.github.io/articles/gettext-iconv-windows.html) — но можно установить и через Chocolate или Git Bash
- Django — автоматически установится из зависимостей  
- pip — актуальная версия  
- ОС — Linux / macOS (рекомендуется), Windows поддерживается

## Настройка окружения

### Склонируйте репозиторий

```bash
git clone https://gitlab.crja72.ru/django/2025/autumn/course/students/347014-alexey-sdvizhkov-course-1474.git

cd 347014-alexey-sdvizhkov-course-1474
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

## Миграции + фикстуры

### Перейдите в lyceum

```bash
cd lyceum
```

### Примените миграции

```bash
python manage.py migrate
```

### Загрузка фикстур (опционально)

```bash
python manage.py loaddata fixtures/data.json
```

## Создание суперпользователя и работа с админкой

### Создайте суперпользователя

```bash
python manage.py createsuperuser
```

### Запустите сервер разработки

```bash
python manage.py runserver
```

### Перейдите по адресу <http://127.0.0.1:8000/admin/>

```text
Введите логин и пароль суперпользователя, чтобы попасть в админку.
```

## Локализация

Для перевода интерфейса используется встроенная система локализации из Django

### Как добавить новый язык

- В файле `settings.py` добавьте язык в список `LANGUAGES`.

- Выполните команды:

```bash
django-admin makemessages -l <код_языка>
django-admin compilemessages
```

- Файлы переводов создаются в locale/<код_языка>/LC_MESSAGES/django.po

## ER-диаграмма базы данных

![ER-диаграмма](ER.jpg)
