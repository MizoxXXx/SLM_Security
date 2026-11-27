'''
Define DATABASE variable in the settings for a django application
'''
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

# Define the SECRET_KEY for the django application
SECRET_KEY = 'django-insecure-#@j-5lfj)5q502=10g063g004=2989=q1&q=6=3@^6@*l74j13=&'

# Define the DEBUG variable for the django application
DEBUG = True

# Define the ALLOWED_HOSTS variable for the django application
ALLOWED_HOSTS = []

# Define the STATIC_URL variable for the django application
STATIC_URL = '/static/'

# Define the STATIC_ROOT variable for the django application
STATIC_ROOT = os.path.join(BASE_DIR, 'static')

# Define the MEDIA_URL variable for the django application
MEDIA_URL = '/media/'

# Define the MEDIA_ROOT variable for the django application
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Define the DEFAULT_AUTO_FIELD variable for the django application
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Define the CORS_ORIGIN_ALLOW_ALL variable for the django application
CORS_ORIGIN_ALLOW_ALL = True

# Define the CORS_ORIGIN_WHITELIST variable for the django application
CORS_ORIGIN_WHITELIST = (
    'http://localhost:3000',
)

# Define the CORS_ALLOW_METHODS variable for the django application
CORS_ALLOW_METHODS = (
    'DELETE',
    'GET',
    'OPTIONS',
    'PATCH',
    'POST',
    'PUT',
)

# Define the CORS_ALLOW_HEADERS variable for