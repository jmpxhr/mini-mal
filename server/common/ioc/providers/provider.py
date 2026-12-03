from collections.abc import Callable

import punq

from server.common.ioc.providers.django import django_provider

type Provider = Callable[[punq.Container], None]

PROVIDERS: tuple[Provider, ...] = (django_provider,)


def build_container() -> punq.Container:
    """Create a container with all project dependencies registered."""
    container = punq.Container()
    for provider in PROVIDERS:
        provider(container)
    return container
