from collections.abc import Callable
from typing import Any

import punq

from server.common.ioc.providers.django import inject_django


def _global_namespace() -> dict[str, Any]:
    from django.conf import LazySettings
    from django.core.cache import BaseCache

    return locals()  # noqa: WPS421


def _create_injector[Thing](
    container: punq.Container,
    localns: dict[str, Any],
) -> Callable[[Thing], Thing]:
    # We need to provide the same string names as we do in the definition.
    localns.pop('container')
    localns.update(_global_namespace())
    # ruff: ignore[private-member-access]
    container.registrations._localns.update(localns)
    return lambda service: service


def populate_dependencies(container: punq.Container) -> punq.Container:
    """Populates dependencies for the container."""

    # Hacks to resolve annotations:
    inject = _create_injector(container, locals())  # noqa: WPS421

    # Deps:
    inject_django(container, inject=inject)
    return container
