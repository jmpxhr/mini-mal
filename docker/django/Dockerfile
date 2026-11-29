# syntax=docker/dockerfile:1

FROM python:3.14.10-slim-bookworm AS development_build

ARG DJANGO_ENV \
  UID=1000 \
  GID=1000

ENV DJANGO_ENV=${DJANGO_ENV} \
  PYTHONFAULTHANDLER=1 \
  PYTHONUNBUFFERED=1 \
  PYTHONHASHSEED=random \
  PYTHONDONTWRITEBYTECODE=1 \
  UV_PROJECT_ENVIRONMENT=/usr/local \
  UV_CACHE_DIR=/var/cache/uv \
  UV_COMPILE_BYTECODE=1 \
  UV_LINK_MODE=copy

SHELL ["/bin/bash", "-eo", "pipefail", "-c"]

# Install uv.
COPY --from=ghcr.io/astral-sh/uv:0.13.10 /uv /uvx /usr/local/bin/

# System dependencies.
RUN apt-get update \
  && apt-get upgrade -y \
  && apt-get install --no-install-recommends -y \
  bash \
  brotli \
  curl \
  gettext \
  git \
  && apt-get purge -y --auto-remove \
  -o APT::AutoRemove::RecommendsImportant=false \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

WORKDIR /code

RUN groupadd -g "${GID}" -r web \
  && useradd -d /code -g web -l -r -u "${UID}" web \
  && chown web:web -R /code \
  && mkdir -p /var/www/django/static /var/www/django/media \
  && chown web:web /var/www/django/static /var/www/django/media

# Dependency files first for Docker layer caching.
COPY --chown=web:web pyproject.toml uv.lock /code/

RUN --mount=type=cache,target="$UV_CACHE_DIR" \
  uv sync --frozen \
  $(if [ "$DJANGO_ENV" = 'production' ]; then echo '--no-dev'; fi) \
  --no-install-project \
  --no-editable

COPY ./docker/django/entrypoint.sh /docker-entrypoint.sh

RUN chmod +x /docker-entrypoint.sh \
  && sed -i 's/\r$//g' /docker-entrypoint.sh

USER web

ENTRYPOINT ["/docker-entrypoint.sh"]


FROM development_build AS production_build

# Copy only what is needed at runtime.
COPY --chown=web:web config /code/config
COPY --chown=web:web locale /code/locale
COPY --chown=web:web server /code/server
COPY --chown=web:web manage.py /code/manage.py

# Gunicorn config and startup script for production.
COPY --chown=web:web \
  docker/django/gunicorn.sh \
  docker/django/gunicorn_config.py \
  /code/docker/django/
