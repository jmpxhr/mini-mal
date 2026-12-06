"""
This module is used to provide configuration, fixtures, and plugins for pytest.
"""

import pytest

pytest_plugins = [
    'plugins.django_settings',
    'plugins.django_zeal',
]


@pytest.fixture(scope='session', autouse=True)
def faker_session_locale() -> list[str]:
    return ['en_US', 'ru_RU']
