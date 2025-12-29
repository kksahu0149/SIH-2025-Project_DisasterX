import os
from pathlib import Path

# ----------------------------
# BASE DIR
# ----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent

# ----------------------------
# GDAL (required for GIS)
# ----------------------------
GDAL_LIBRARY_PATH = r"C:\Users\Anil\miniconda3\envs\ndma_env\Library\bin\gdal.dll"

# ----------------------------
# SECURITY
# ----------------------------
SECRET_KEY = "django-insecure-421l#8z&j1w#02&lahyq1c#$i!ji=z1!(dzjokhbvb(h)!x(og"
DEBUG = True
ALLOWED_HOSTS = ["*"]

# ----------------------------
# INSTALLED APPS
# ----------------------------
INSTALLED_APPS = [
    # Django default
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party
    "rest_framework",
    "corsheaders",
    "rest_framework_simplejwt",
    'auth_api',

    # NDMA apps
    "ndma_users",
    "ndma_trainings",
    "ndma_feedback",
    "ndma_ai_models",
]

# ----------------------------
# MIDDLEWARE
# ----------------------------
MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",  # must be first
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ----------------------------
# ROOT URLS
# ----------------------------
ROOT_URLCONF = "ndma_project.urls"

# ----------------------------
# TEMPLATES (React integration)
# ----------------------------
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],  # React index.html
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

# ----------------------------
# WSGI
# ----------------------------
WSGI_APPLICATION = "ndma_project.wsgi.application"

# ----------------------------
# DATABASE (PostGIS)
# ----------------------------
DATABASES = {
    'default': {
        'ENGINE': 'django.contrib.gis.db.backends.postgis',
        'NAME': 'ndma_db',
        'USER': 'postgres',
        'PASSWORD': 'kksahuji',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# ----------------------------
# AUTH PASSWORD VALIDATION
# ----------------------------
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ----------------------------
# INTERNATIONALIZATION
# ----------------------------
LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

# ----------------------------
# STATIC FILES (React + Django)
# ----------------------------
STATIC_URL = "/static/"

# React build static files (used during development)
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, "static"),  # React build files go here
]

# collectstatic output
STATIC_ROOT = os.path.join(BASE_DIR, "staticfiles")

# Media files
MEDIA_URL = "/media/"
MEDIA_ROOT = os.path.join(BASE_DIR, "media")

# ----------------------------
# AUTH USER MODEL
# ----------------------------
AUTH_USER_MODEL = "ndma_users.User"

# ----------------------------
# CORS (React frontend can call API)
# ----------------------------
CORS_ALLOW_ALL_ORIGINS = True

# ----------------------------
# REST FRAMEWORK (JWT)
# ----------------------------
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.AllowAny",
    ],
}

# ----------------------------
# DEFAULT PRIMARY KEY
# ----------------------------
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
