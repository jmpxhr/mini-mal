# django-modern-rest
# https://django-modern-rest.readthedocs.io

from dmr.openapi import OpenAPIConfig
from dmr.settings import SettingsDict

DMR_SETTINGS = SettingsDict(
    openapi_config=OpenAPIConfig(title='Django Shortify', version='1'),
)
