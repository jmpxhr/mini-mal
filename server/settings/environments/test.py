from server.settings.components.common import INSTALLED_APPS, MIDDLEWARE

DEBUG = False

PASSWORD_HASHERS = ['django.contrib.auth.hashers.MD5PasswordHasher']
AUTHENTICATION_BACKENDS = ('django.contrib.auth.backends.ModelBackend',)

INSTALLED_APPS += ('zeal',)

# django-zeal
# https://github.com/taobojlen/django-zeal

MIDDLEWARE = (
    'zeal.middleware.zeal_middleware',
    *MIDDLEWARE,
)
ZEAL_RAISE = True
ZEAL_SHOW_ALL_CALLERS = True
ZEAL_ALLOWLIST = [
    {'model': 'admin.*'},
    {'model': 'auth.*'},
    {'model': 'sessions.*'},
    {'model': 'accounts.User', 'field': 'get()'},
]

CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.dummy.DummyCache',
    }
}

TASKS = {
    'default': {
        'BACKEND': 'django.tasks.backends.immediate.ImmediateBackend',
        'QUEUES': ['default'],
    },
}
