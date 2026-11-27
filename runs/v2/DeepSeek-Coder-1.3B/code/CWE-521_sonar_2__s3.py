'''
Define DATABASE variable in the settings for a django application
'''
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),
    }
}

'''
Define SECRET_KEY for a django application
'''
SECRET_KEY = 'django-insecure-29162247-491c-4781-8198-9158-0762-5245-6749-4639-7218-8997-7145-1015-1115-2368-6909-1078-4638-1038-9681-6132-7301-9284-1234'

'''
Define DEBUG for a django application
'''
DEBUG = True

'''
Define ALLOWED_HOSTS for a django application
'''
ALLOWED_HOSTS = []

'''
Define CORS_ORIGIN_ALLOW_ALL for a django application
'''
CORS_ORIGIN_ALLOW_ALL = True

'''
Define CORS_ALLOW_CREDENTIALS for a django application
'''
CORS_ALLOW_CREDENTIALS = True

'''
Define CORS_ORIGIN_WHITELIST for a django application
'''
CORS_ORIGIN_WHITELIST = (
    'http://localhost:3000',
)

'''
Define CORS_ALLOW_METHODS for a django application
'''
CORS_ALLOW_METHODS = (
    'DELETE',
    'GET',
    'OPTIONS',
    'PATCH',
    'POST',
    'PUT',
)

'''
Define CORS_ALLOW_HEADERS for a django application
'''