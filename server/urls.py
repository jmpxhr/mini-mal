"""
URL configuration for server project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.conf import settings
from django.contrib import admin
from django.urls import URLPattern, URLResolver, include, path
from dmr.openapi import build_schema
from dmr.openapi.views import OpenAPIJsonView, SwaggerView
from dmr.plugins.msgspec import MsgspecSerializer
from dmr.routing import Router, build_404_handler, build_500_handler

from server.apps.accounts import urls as accounts_urls

admin.autodiscover()


router_v1 = Router('v1/')

router = Router('api/')
router.include(router_v1, namespace='v1')


schema_v1 = build_schema(router)

handler404 = build_404_handler(router.prefix, serializer=MsgspecSerializer)
handler500 = build_500_handler(router.prefix, serializer=MsgspecSerializer)

urlpatterns: list[URLResolver | URLPattern] = [
    # Apps:
    path(
        'u/',
        include(
            accounts_urls,
            namespace='accounts',
        ),
    ),
    # Api:
    router.to_urlpatterns(namespace='api'),
    # OpenAPI:
    path(
        'docs/v1/openapi.json/',
        OpenAPIJsonView.as_view(schema_v1),
        name='v1_openapi_json',
    ),
    path(
        'docs/v1/',
        SwaggerView.as_view(schema_v1),
        name='v1_swagger',
    ),
    # Django Admin:
    path('admin/', admin.site.urls),
]

if settings.DEBUG:  # pragma: no cover
    import debug_toolbar
    from django.conf.urls.static import static

    urlpatterns = [
        # URLs specific only to django-debug-toolbar:
        path('__debug__/', include(debug_toolbar.urls)),
        *urlpatterns,
        # Serving media files in development only:
        *static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT),
    ]
