# Task framework settings
# https://docs.djangoproject.com/en/6.0/topics/tasks/

# TODO: change backend to ?
TASKS = {
    'default': {
        'BACKEND': 'django.tasks.backends.immediate.ImmediateBackend',
        'QUEUES': ['default'],
    },
}
