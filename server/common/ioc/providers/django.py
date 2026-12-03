import punq


def django_provider(container: punq.Container) -> None:
    from django.conf import LazySettings, settings

    container.register(
        LazySettings,
        instance=settings,
        scope=punq.Scope.singleton,
    )
