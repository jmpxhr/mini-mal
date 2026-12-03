import logging
import socket

from django.utils.csp import CSP

from server.settings.components import BASE_DIR, config
from server.settings.components.common import INSTALLED_APPS, MIDDLEWARE
from server.settings.components.database import DATABASES
from server.settings.components.security import CORS_ALLOWED_ORIGINS, SECURE_CSP

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True


ALLOWED_HOSTS = [
    config('DOMAIN_NAME'),
    'localhost',
    '0.0.0.0',  # ruff: ignore[hardcoded-bind-all-interfaces]
    '127.0.0.1',
    '[::1]',
]

# Installed apps for development only:

INSTALLED_APPS += (
    # Better debug:
    'debug_toolbar',
    'zeal',
    # Linting migrations:
    'django_migration_linter',
    # Detect unsafe migrations:
    'django_safe_migrations',
    # django-extra-checks:
    'extra_checks',
    # django-watchfiles
    'django_watchfiles',
)

# Django debug toolbar:
# https://django-debug-toolbar.readthedocs.io

MIDDLEWARE += ('debug_toolbar.middleware.DebugToolbarMiddleware',)

# https://django-debug-toolbar.readthedocs.io/en/stable/installation.html#configure-internal-ips
try:  # This might fail on some OS
    INTERNAL_IPS = [
        '{}.1'.format(ip[: ip.rfind('.')])
        for ip in socket.gethostbyname_ex(socket.gethostname())[2]
    ]
except OSError:  # pragma: no cover
    INTERNAL_IPS = []
INTERNAL_IPS += ['127.0.0.1', '10.0.2.2']


# This will make debug toolbar to work with django-csp,
# since `ddt` loads some scripts from `ajax.googleapis.com`:
SECURE_CSP['script-src'] += ['https://ajax.googleapis.com']
SECURE_CSP['img-src'] += ['data:']
SECURE_CSP['connect-src'] += [CSP.SELF]

# django-cors-headers

CORS_ALLOWED_ORIGINS.extend([
    'http://localhost',
    'http://127.0.0.1',
])


# django-zeal
# https://github.com/taobojlen/django-zeal

# Should be the first in line:
MIDDLEWARE = (
    'zeal.middleware.zeal_middleware',
    *MIDDLEWARE,
)

# Logging N+1 requests:
ZEAL_RAISE = True  # comment out if you want to allow N+1 requests
ZEAL_SHOW_ALL_CALLERS = True
ZEAL_LOGGER = logging.getLogger('django')
ZEAL_ALLOWLIST = [
    {'model': 'admin.*'},
]

# django-migration-linter
# https://github.com/3YOURMIND/django-migration-linter

MIGRATION_LINTER_OPTIONS = {
    'exclude_apps': [],
    'exclude_migration_tests': ['CREATE_INDEX', 'CREATE_INDEX_EXCLUSIVE'],
    'warnings_as_errors': True,
}

# django-safe-migrations
# https://github.com/YasserShkeir/django-safe-migrations

SAFE_MIGRATIONS = {
    'EXCLUDED_APPS': [],
    'DISABLED_RULES': [
        'SM028',  # Prefer bigint over int
    ],
    'FAIL_ON_WARNING': True,
}

# django-extra-checks
# https://github.com/kalekseev/django-extra-checks

EXTRA_CHECKS = {
    'checks': [
        # Forbid `unique_together`:
        'no-unique-together',
        # Each model must be registered in admin:
        'model-admin',
        # FileField/ImageField must have non empty `upload_to` argument:
        'field-file-upload-to',
        # Text fields shouldn't use `null=True`:
        'field-text-null',
        # Don't pass `null=False` to model fields (this is django default)
        'field-null',
        # ForeignKey fields must specify db_index explicitly if used in
        # other indexes:
        {'id': 'field-foreign-key-db-index', 'when': 'indexes'},
        # If field nullable `(null=True)`,
        # then default=None argument is redundant and should be removed:
        'field-default-null',
        # Fields with choices must have companion CheckConstraint
        # to enforce choices on database level
        'field-choices-constraint',
    ],
}

# Disable persistent DB connections
# https://docs.djangoproject.com/en/6.1/ref/databases/#caveats
DATABASES['default']['CONN_MAX_AGE'] = 0

# Save development emails to files instead of sending them via SMTP:
MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.filebased.EmailBackend',
        'OPTIONS': {
            'file_path': BASE_DIR.joinpath('emails'),
        },
    },
}
