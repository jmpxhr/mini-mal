set shell := ["bash", "-eu", "-o", "pipefail", "-c"]
set dotenv-load := false

# Do not update the env, when running
export UV_NO_SYNC := '1'

# List all available recipes
[default]
_default:
    @just --list --unsorted --list-submodules

# Install project dependencies
[group('dev')]
install *args='':
    uv sync --all-groups {{ args }}

# Format code with ruff
[group('format')]
format:
    uv run ruff format
    uv run djangofmt check --fix .

# Run all linters
[group('lint')]
lint:
    uv run ruff check --exit-non-zero-on-fix
    uv run ruff format --check --diff
    uv run djangofmt check --show-fixes server/
    uv run flake8 server

# Run all checks
[group('dev')]
[group('tests')]
test: lint type-check unit django_checks

# Run django checks
[group('tests')]
[no-exit-message]
django_checks:
    uv run manage.py check

# Run unit tests
[env('DJANGO_ENV', 'test')]
[group('tests')]
[no-exit-message]
unit:
    uv run pytest

# Remove cache dirs
[group('dev')]
remove_cache:
    rm -rf .ruff_cache
    rm -rf .mypy_cache
    rm -rf .pytest_cache
    rm -rf .cache
    rm -rf .ipython
    rm -rf .hypothesis

# Run all type checkers
[group('type-check')]
type-check:
    uv run mypy . --show-traceback
    uv run pyrefly check --remove-unused-ignores

# Start dev server (pass compose flags, e.g. `just run -d`)
[group('server')]
up *args='':
    docker compose up {{ args }}

# Manage Django
[group('server')]
manage *args:
    uv run  manage.py {{ args }}

# Run interactive shell
[group('server')]
shell mode="local" *args:
    #!/usr/bin/env bash
    if [ "{{ mode }}" = "-c" ]; then
        docker compose exec web python manage.py shell {{ args }}
    else
        uv run manage.py shell {{ args }}
    fi

# Apply migrations
[group('db')]
migrate *args:
    uv run manage.py migrate {{ args }}

# Create migrations
[group('db')]
make-migrations *args:
    uv run manage.py makemigrations {{ args }} --lint
