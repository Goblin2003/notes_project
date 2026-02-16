#Содержит основные настройки джанго проекта
#(конфигурация приложений, шаблонов, мидлваров...)
import os
from pathlib import Path
from decouple import config


#Bazovaiz directoria
BASE_DIR = Path(__file__).resolve().parent.parent


#Секретный ключ для безопастности
SECRET_KEY = config('SECRET_KEY')
#Режим отладки
DEBUG = config('DEBUG', default=False, cast=bool)

#Список разрешённых хостов
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='').split(',')

# Список встроенный джанго приложений
DJANGO_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]
# Список сторонний приложений
THIRD_PATY_APPS = [
	'rest_framework',
	'corsheaders',
]
# Список локальных приложений
LOCAL_APPS =[
    'apps.notes',
]
#Общий список
INSTALLED_APPS = DJANGO_APPS +THIRD_PATY_APPS+LOCAL_APPS

#Список middleware для обработки запросов
MIDDLEWARE = [
	'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
# Корневой url файл
ROOT_URLCONF = 'backend.urls'

# Конфигурация шаблонов Django
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'backend.wsgi.application'



# Конфигурация bd
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('POSTGRES_DB',default='modelhub'),
		'USER': config('POSTGRES_USER',default='postgres'),
		'PASSWORD': config('POSTGRES_PASSWORD',default='password'),
		'HOST': config('POSTGRES_HOST',default='localhost'),
		'PORT': config('POSTGRES_PORT',default='5432'),
		'ATOMIC_REQUEST': True, 
    }
}


# Password validation валидаторы паролей

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Настройка Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True


#Настройка статических файлов
STATIC_URL = 'static/' # URL static
STATIC_ROOT = BASE_DIR / 'staticfiles' # Path для собранных файлов статики

# Настройки REST framework
REST_FRAMEWORK = {
	'DEFAULT_PERMISSION_CLASSES':[
		'rest_framework.permissions.AllowAny', #РАзрешить доступ всем
    ],
	'DEFAULT_THROTTLE_CLASSES':[
		'rest_framework.throttling.AnonRateThrottle', # Ограничение запросов для анонимов
    ],
	'DEFAULT_THROTTLE_RATES':{
		'anon': '100/hour', #Лимит запросов для анонимных пользователй
    },
	'DEFAULT_RENDERER_CLASSES':[
		'rest_framework.renderers.JSONRenderer', #РЕндеринг в JSoN
    ],
	'DEFAULT_PARSER_CLASSES':[
		'rest_framework.parsers.JSONParser', #Парсинг JSON - данных
    ],	
}
# Настройка корс для разработки и продакшена
if DEBUG:
	CORS_ALLOW_ALL_ORIGIN = True
else:
	CORS_ALLOWED_ORIGINS = [ # Разрешённые источники
		'http://localhost:3000',
		'http://127.0.0.1:3000',
    ]
#Настройки безопастности
SECURE_BROWSER_XSS_FILTER = True # Защита от XSS - атак
SECURE_CONTENT_TYPE_NOSNIFF = True # Запрет MIME -типов
X_FRAME_OPTIONS = 'DENY' #Защита от кликджекинга
#Настройка логирования
LOGGING = {
	'version':1,
	'disable_existing_loggers': False,
	'handlers':{
		'file':{
			'level': 'INFO',# Уровень логирования
			'class': 'logging.FileHandler',# Логирование в файл
			'filename': BASE_DIR / 'debug.log' # Путь к файлу логов
        },
    },
	'loggers':{
		'django':{
			'handlers': ['file'], # Используемый обработчик
			'level': 'INFO',# Уровень логирования
			'propagate': True,# Передача логов родительским логгерам
        },
    },
}
