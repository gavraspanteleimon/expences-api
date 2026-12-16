# expenses_service/settings.py
# All the settings of the Django project in one file.
# Secrets (SECRET_KEY, DB password, ...) live in .env (NOT on GitHub).
# .env.example (on GitHub) only shows WHICH variables are needed, without real values.
 
import os  # to read environment variables with os.getenv()
from datetime import timedelta  # to describe durations, e.g. timedelta(days=1) for JWT
from pathlib import Path  # nicer way to work with file/folder paths
 
from dotenv import load_dotenv  # python-dotenv: reads the .env file
 
BASE_DIR = Path(__file__).resolve().parent.parent  # the project root folder (where manage.py is)
 
load_dotenv(BASE_DIR / '.env')  # load the .env values so os.getenv() can find them
 
 
# ----------------------------- Security -----------------------------
 
SECRET_KEY = os.getenv('SECRET_KEY')  # secret used to sign sessions and JWT tokens; comes from .env
 
DEBUG = os.getenv('DEBUG') == 'True'  # .env values are text, so we compare with the text 'True' -> True/False
 
ALLOWED_HOSTS = []  # which domains may serve the site; empty is OK for localhost while DEBUG=True
 
 
# ---------------------------- Applications ----------------------------
 
INSTALLED_APPS = [  # every app Django should load
    'django.contrib.admin',  # the /admin/ site
    'django.contrib.auth',  # users, passwords, permissions
    'django.contrib.contenttypes',  # needed by auth and admin
    'django.contrib.sessions',  # login sessions (used by /admin/)
    'django.contrib.messages',  # one-time messages (used by /admin/)
    'django.contrib.staticfiles',  # serves CSS/JS (e.g. for admin and Swagger)
    'rest_framework',  # Django REST Framework: builds the API
    'drf_spectacular',  # generates the Swagger docs
    'django_filters',  # ?field=value filtering (pip install django-filter)
    'expenses',  # our own app
]
 
MIDDLEWARE = [  # "checkpoints" every request passes through, top to bottom
    'django.middleware.security.SecurityMiddleware',  # basic security headers
    'django.contrib.sessions.middleware.SessionMiddleware',  # enables sessions
    'django.middleware.common.CommonMiddleware',  # small fixes, e.g. adds the trailing slash
    'django.middleware.csrf.CsrfViewMiddleware',  # protects forms from fake requests
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # puts the logged-in user in request.user
    'django.contrib.messages.middleware.MessageMiddleware',  # enables one-time messages
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # stops the site being shown inside other sites
]
 
ROOT_URLCONF = 'expenses_service.urls'  # the main urls.py file
 
TEMPLATES = [  # settings for HTML templates (used by admin and Swagger pages)
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Django's template engine
        'DIRS': [],  # extra template folders (we have none)
        'APP_DIRS': True,  # look for templates inside each app
        'OPTIONS': {
            'context_processors': [  # variables every template gets automatically
                'django.template.context_processors.request',  # the request
                'django.contrib.auth.context_processors.auth',  # the user
                'django.contrib.messages.context_processors.messages',  # the messages
            ],
        },
    },
]
 
WSGI_APPLICATION = 'expenses_service.wsgi.application'  # entry point for real servers (e.g. Gunicorn later)
 
 
# ------------------ Database: PostgreSQL in Docker ------------------
# Start it every morning with: docker compose up -d
 
DATABASES = {
    'default': {  # the main database
        'ENGINE': 'django.db.backends.postgresql',  # use PostgreSQL instead of sqlite3
        'NAME': os.getenv('POSTGRES_DB'),  # database name, from .env
        'USER': os.getenv('POSTGRES_USER'),  # database user, from .env
        'PASSWORD': os.getenv('POSTGRES_PASSWORD'),  # database password, from .env
        'HOST': os.getenv('DB_HOST'),  # where it runs: localhost
        'PORT': os.getenv('DB_PORT'),  # 5434 = the Docker port on our PC
    }
}
 
 
# ------------------------ Password validation ------------------------
 
AUTH_PASSWORD_VALIDATORS = [  # rules checked when a user sets a password
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},  # not similar to the username
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},  # at least 8 characters
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},  # not a common password like "123456"
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},  # not only numbers
]
 
 
# ------------------------ Language and time ------------------------
 
LANGUAGE_CODE = 'en-us'  # language of Django messages
TIME_ZONE = 'UTC'  # time zone used for dates
USE_I18N = True  # turn on translations
USE_TZ = True  # store dates with time zone info
 
 
# --------------------------- Static files ---------------------------
 
STATIC_URL = 'static/'  # URL prefix for CSS/JS files
 
 
# ------------------------------- Email -------------------------------
 
MAILERS = {  # email settings
    'default': {
        'BACKEND': 'django.core.mail.backends.console.EmailBackend',  # print emails in the terminal instead of sending
    },
}
 
 
# ----------------------- Django REST Framework -----------------------
 
REST_FRAMEWORK = {  # global settings for the whole API
    'DEFAULT_AUTHENTICATION_CLASSES': (  # HOW a user proves who they are
        'rest_framework_simplejwt.authentication.JWTAuthentication',  # header "Authorization: Bearer <access token>"
    ),
    'DEFAULT_PERMISSION_CLASSES': (  # WHO may use the API by default
        'rest_framework.permissions.IsAuthenticated',  # only logged-in users
    ),
    'DEFAULT_SCHEMA_CLASS': 'drf_spectacular.openapi.AutoSchema',  # builds the schema that Swagger shows
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',  # split lists into pages (?page=2)
    'PAGE_SIZE': 10,  # items per page (we started with 2 to see it working)
}  # careful: a typo in a key (e.g. 'DFAULT_...') is silently ignored
 
 
# --------------------------------- JWT ---------------------------------
 
SIMPLE_JWT = {  # settings of djangorestframework-simplejwt
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),  # access token (goes in Swagger "Authorize") lives 1 day; DEV ONLY, prod = 5-15 min
    'REFRESH_TOKEN_LIFETIME': timedelta(days=3),  # refresh token (only for /api/token/refresh/) lives 3 days
}
 
 
# ------------------------ Swagger (drf-spectacular) ------------------------
 
SPECTACULAR_SETTINGS = {  # settings of the Swagger page
    'TITLE': 'Expenses API',  # title at the top of Swagger
    'DESCRIPTION': 'API for managing expenses and categories',  # text under the title
    'VERSION': '1.0.0',  # version of our API
    'SWAGGER_UI_SETTINGS': {'persistAuthorization': True},  # keep the token after F5
}
 
 
# ------------------------------- Logging -------------------------------
# Writes log lines to the terminal AND to logs/app.log
 
LOGS_DIR = BASE_DIR / 'logs'  # the logs folder inside the project (FIXED: was written twice)
LOGS_DIR.mkdir(exist_ok=True)  # create it if it does not exist (no error if it does)
 
LOGGING = {
    'version': 1,  # format version of this dict; always 1
    'disable_existing_loggers': False,  # keep Django's own loggers working
 
    'formatters': {  # HOW a log line looks
        'simple': {  # a formatter we name "simple"
            'format': '[{asctime}] {levelname} {name}: {message}',  # [time] LEVEL who: message
            'style': '{',  # placeholders use {} (like f-strings)
        },
    },
 
    'handlers': {  # WHERE a log line goes ("delivery addresses")
        'console': {  # handler 1, named "console"
            'class': 'logging.StreamHandler',  # print to the terminal (the runserver window)
            'formatter': 'simple',  # use the "simple" look
        },
        'file': {  # handler 2, named "file"
            'class': 'logging.FileHandler',  # write into a file
            'filename': LOGS_DIR / 'app.log',  # the file: logs/app.log (in .gitignore)
            'formatter': 'simple',  # same look as the console
            'encoding': 'utf-8',  # so Greek text is saved correctly
        },
    },
 
    'loggers': {  # WHO writes and from which level up (DEBUG < INFO < WARNING < ERROR < CRITICAL)
        'expenses': {  # our app; also covers "expenses.views", "expenses.models", ...
            'handlers': ['console', 'file'],  # send its lines to BOTH the terminal and the file
            'level': 'INFO',  # keep INFO and above, ignore DEBUG
        },
        'django.request': {  # Django's own logger for request errors
            'handlers': ['console', 'file'],  # also to the terminal and the file
            'level': 'ERROR',  # only errors (e.g. 500)
        },
    },
}
 