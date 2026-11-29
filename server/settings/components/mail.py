# Email
# https://docs.djangoproject.com/en/6.1/topics/email/#topic-email-configuration

# TODO: add proper configuration
MAILERS = {
    'default': {
        'BACKEND': 'django.core.mail.backends.smtp.EmailBackend',
        'OPTIONS': {
            'host': 'localhost',
            'timeout': 5,
        },
    },
}
