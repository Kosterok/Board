from pathlib import Path
import os
from dotenv import load_dotenv

from pathlib import Path
import os

SECRET_KEY='dev-secret'
DEBUG= True
ALLOWED_HOSTS=['*']
LOGOUT_REDIRECT_URL = '/'

BASE_DIR = Path(__file__).resolve().parent.parent
EMAIL_HOST='smtp.yandex.ru'
EMAIL_PORT=465
EMAIL_USE_SSL=True
EMAIL_USE_TLS=False
EMAIL_HOST_USER='kb@emsoft.ru'
EMAIL_HOST_PASSWORD='tfmycqduypzafqqs'
DEFAULT_FROM_EMAIL='kb@emsoft.ru'
EMAIL_BACKEND="django.core.mail.backends.smtp.EmailBackend"

SITE_URL= "http://127.0.0.1:8000"

INSTALLED_APPS = [
'django.contrib.admin',
'django.contrib.auth',
'django.contrib.contenttypes',
'django.contrib.sessions',
'django.contrib.messages',
'django.contrib.staticfiles',
'board',
]


MIDDLEWARE = [
'django.middleware.security.SecurityMiddleware',
'django.contrib.sessions.middleware.SessionMiddleware',
'django.middleware.common.CommonMiddleware',
'django.middleware.csrf.CsrfViewMiddleware',
'django.contrib.auth.middleware.AuthenticationMiddleware',
'django.contrib.messages.middleware.MessageMiddleware',
'django.middleware.clickjacking.XFrameOptionsMiddleware',
]


ROOT_URLCONF = 'board_project.urls'


TEMPLATES = [
{
'BACKEND': 'django.template.backends.django.DjangoTemplates',
'DIRS': [BASE_DIR / 'templates'],
'APP_DIRS': True,
'OPTIONS': {
'context_processors': [
'django.template.context_processors.debug',
'django.template.context_processors.request',
'django.contrib.auth.context_processors.auth',
'django.contrib.messages.context_processors.messages',
],
},
},
]


WSGI_APPLICATION = 'board_project.wsgi.application'
ASGI_APPLICATION = 'board_project.asgi.application'


# DB: SQLite по умолчанию
DATABASES = {
'default': {
'ENGINE': 'django.db.backends.sqlite3',
'NAME': BASE_DIR / 'db.sqlite3',
}
}


AUTH_PASSWORD_VALIDATORS = [
{'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
{'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator', 'OPTIONS': {'min_length': 8}},
{'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
{'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]


LANGUAGE_CODE = 'ru-ru'
TIME_ZONE = 'Europe/Moscow'
USE_I18N = True
USE_TZ = True


SITE_URL = os.getenv('SITE_URL', 'http://127.0.0.1:8000')
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']