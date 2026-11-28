from collections.abc import Callable
from typing import Any

import punq

from server.common.ioc.providers.django import inject_django


def populate_dependencies(container: punq.Container) -> punq.Container:
    """Populates dependencies for the container."""

    inject_django(container)
    return container
