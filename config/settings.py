import os
from pathlib import Path
from datetime import timedelta
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-insecure-change-me')
DEBUG = os.getenv('DEBUG', '1') == '1'
ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '*').split(',')
INSTALLED_APPS = [
 'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles','django.contrib.postgres',
 'rest_framework','rest_framework_simplejwt','django_filters','drf_spectacular','storages',
 'biblioteca.apps.academico.apps.AcademicoConfig','biblioteca.apps.usuarios.apps.UsuariosConfig','biblioteca.apps.tesis.apps.TesisConfig',
]
MIDDLEWARE = ['django.middleware.security.SecurityMiddleware','django.contrib.sessions.middleware.SessionMiddleware','django.middleware.common.CommonMiddleware','django.middleware.csrf.CsrfViewMiddleware','django.contrib.auth.middleware.AuthenticationMiddleware','django.contrib.messages.middleware.MessageMiddleware','django.middleware.clickjacking.XFrameOptionsMiddleware']
ROOT_URLCONF='config.urls'
TEMPLATES=[{'BACKEND':'django.template.backends.django.DjangoTemplates','DIRS':[],'APP_DIRS':True,'OPTIONS':{'context_processors':['django.template.context_processors.request','django.contrib.auth.context_processors.auth','django.contrib.messages.context_processors.messages']}}]
WSGI_APPLICATION='config.wsgi.application'
DATABASES={'default': {'ENGINE': os.getenv('DB_ENGINE','django.db.backends.postgresql'), 'NAME': os.getenv('POSTGRES_DB','biblioteca'), 'USER': os.getenv('POSTGRES_USER','biblioteca'), 'PASSWORD': os.getenv('POSTGRES_PASSWORD','biblioteca'), 'HOST': os.getenv('POSTGRES_HOST','localhost'), 'PORT': os.getenv('POSTGRES_PORT','5432')}}
if os.getenv('SQLITE_DEV') == '1': DATABASES={'default': {'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
AUTH_PASSWORD_VALIDATORS=[]
LANGUAGE_CODE='es-cl'; TIME_ZONE='America/Santiago'; USE_I18N=True; USE_TZ=True
STATIC_URL='static/'; MEDIA_URL='media/'; MEDIA_ROOT=BASE_DIR/'media'; DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
REST_FRAMEWORK={'DEFAULT_AUTHENTICATION_CLASSES':['rest_framework_simplejwt.authentication.JWTAuthentication'],'DEFAULT_PERMISSION_CLASSES':['rest_framework.permissions.IsAuthenticatedOrReadOnly'],'DEFAULT_FILTER_BACKENDS':['django_filters.rest_framework.DjangoFilterBackend','rest_framework.filters.SearchFilter','rest_framework.filters.OrderingFilter'],'DEFAULT_SCHEMA_CLASS':'drf_spectacular.openapi.AutoSchema'}
SIMPLE_JWT={'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60), 'REFRESH_TOKEN_LIFETIME': timedelta(days=7)}
SPECTACULAR_SETTINGS={'TITLE':'BiblioTesis Nacional API','DESCRIPTION':'API para Biblioteca Nacional de Tesis de Instituto Técnico','VERSION':'1.0.0'}
CELERY_BROKER_URL=os.getenv('REDIS_URL','redis://localhost:6379/0'); CELERY_RESULT_BACKEND=CELERY_BROKER_URL
AWS_ACCESS_KEY_ID=os.getenv('AWS_ACCESS_KEY_ID'); AWS_SECRET_ACCESS_KEY=os.getenv('AWS_SECRET_ACCESS_KEY'); AWS_STORAGE_BUCKET_NAME=os.getenv('AWS_STORAGE_BUCKET_NAME'); AWS_S3_ENDPOINT_URL=os.getenv('AWS_S3_ENDPOINT_URL'); AWS_S3_REGION_NAME=os.getenv('AWS_S3_REGION_NAME','auto'); AWS_QUERYSTRING_EXPIRE=900
if AWS_STORAGE_BUCKET_NAME: DEFAULT_FILE_STORAGE='storages.backends.s3boto3.S3Boto3Storage'
