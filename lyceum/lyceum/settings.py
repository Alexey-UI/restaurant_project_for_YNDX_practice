import os
from pathlib import Path
import sys

from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / '.env')


SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'fake-key')

TRUTHY_VALUES = {'', 'true', '1', 'True', 'YES', 'yes', 'y', 'Y'}
DEBUG = os.getenv('DJANGO_DEBUG', 'False').lower() in TRUTHY_VALUES

ALLOWED_HOSTS = os.getenv('DJANGO_ALLOWED_HOSTS', '*').split(',')

ALLOW_REVERSE = os.getenv('DJANGO_ALLOW_REVERSE', 'True') in TRUTHY_VALUES

IS_TESTING = any(arg in sys.argv for arg in ('test', 'pytest'))

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'sorl.thumbnail',
    # Custom apps
    'about.apps.AboutConfig',
    'catalog.apps.CatalogConfig',
    'core.apps.CoreConfig',
    'homepage.apps.HomepageConfig',
    'download.apps.DownloadConfig',
    'feedback.apps.FeedbackConfig',
    'users.apps.UsersConfig',
    'rating.apps.RatingConfig',
    'statistic.apps.StatisticConfig',
    # допы
    'django_ckeditor_5',
    'django_cleanup.apps.CleanupConfig',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'lyceum.middleware.ReverseMiddleware',
    'timezone.middleware.TimezoneMiddleware',
    'users.middleware.UserProxyMiddleware',
]

INTERNAL_IPS = ['127.0.0.1']

if DEBUG and not IS_TESTING:
    INSTALLED_APPS += ['debug_toolbar']
    MIDDLEWARE.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')

ROOT_URLCONF = 'lyceum.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'lyceum' / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'users.context_processors.birthday_users',
            ],
        },
    },
]

WSGI_APPLICATION = 'lyceum.wsgi.application'


DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'lyceum' / 'db.sqlite3',
    },
}


AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': (
            'django.contrib.auth.password_validation'
            '.UserAttributeSimilarityValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation.MinimumLengthValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation'
            '.CommonPasswordValidator'
        ),
    },
    {
        'NAME': (
            'django.contrib.auth.password_validation'
            '.NumericPasswordValidator'
        ),
    },
]

EMAIL_BACKEND = 'django.core.mail.backends.filebased.EmailBackend'
EMAIL_FILE_PATH = BASE_DIR / 'lyceum' / 'send_mail'
DJANGO_MAIL = os.getenv('DJANGO_MAIL', 'pupupu@example.com')

LANGUAGES = [
    ('en', gettext_lazy('English')),
    ('ru', gettext_lazy('Russian')),
]

LANGUAGE_CODE = 'en'

TIME_ZONE = 'UTC'

USE_I18N = True
USE_L10N = True
USE_TZ = True


STATIC_URL = 'static/'
STATICFILES_DIRS = [
    BASE_DIR / 'lyceum' / 'frontend_static',
]
STATIC_ROOT = BASE_DIR / 'lyceum' / 'staticfiles'

MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'lyceum' / 'media'

CKEDITOR_5_CONFIGS = {
    'default': {
        'toolbar': [
            'heading',
            '|',
            'bold',
            'italic',
            'underline',
            '|',
            'alignment',
            '|',
            'link',
            'blockQuote',
            '|',
            'undo',
            'redo',
        ],
        'height': 300,
        'width': '100%',
    },
}

CKEDITOR_UPLOAD_PATH = 'uploads/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOCALE_PATHS = [
    BASE_DIR / 'lyceum' / 'locale',
]


LOGIN_URL = reverse_lazy('users:login')
LOGIN_REDIRECT_URL = reverse_lazy('users:profile')
LOGOUT_REDIRECT_URL = reverse_lazy('users:login')

DJANGO_DEFAULT_USER_IS_ACTIVE = os.getenv(
    'DJANGO_DEFAULT_USER_IS_ACTIVE',
    None,
)

if DEBUG:
    DEFAULT_USER_IS_ACTIVE = True
else:
    temp = os.getenv('DJANGO_DEFAULT_USER_IS_ACTIVE', 'False').lower()
    DEFAULT_USER_IS_ACTIVE = temp in TRUTHY_VALUES

MAX_AUTH_ATTEMPTS = os.getenv('DJANGO_MAX_AUTH_ATTEMPTS', '5')

AUTHENTICATION_BACKENDS = [
    'users.backends.EmailBackend',
    'django.contrib.auth.backends.ModelBackend',
]
