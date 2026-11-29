import importlib
from functools import cache
from typing import Any, cast, final

import punq


@cache
def get_container() -> punq.Container:
    """Build and cache the application container."""
    # Imported lazily so `server.common` does not statically depend on
    # the project-wide DI bootstrap.
    implemented = importlib.import_module('server.common.ioc.providers.provider')
    return cast(punq.Container, implemented.build_container())


class HasContainer:
    """
    Base class for all parts that use ``resolve()`` function.

    Must be the first base class.
    """

    __slots__ = ('_container',)

    def __init__(
        self,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        """Create or reuse a container with dependencies for this class."""
        super().__init__(*args, **kwargs)
        self._container = get_container()

    @final
    def resolve[Thing](self, thing: type[Thing]) -> Thing:
        """Resolve a dependency."""
        return self._container.resolve(thing)
