set shell := ["bash", "-eu", "-o", "pipefail", "-c"]
set dotenv-load := false

# Allow recipes to forward their arguments with "$@".
set positional-arguments

# Do not update the env, when running
export UV_NO_SYNC := '1'

# Every recipe runs inside the development container.
compose := 'docker compose'

# Service that has the project mounted at /code.
service := 'web'

# Run a command in the running `web` container,
# falling back to a one-off container when it is not up.
[no-exit-message]
[script('bash')]
_web *args:
    set -euo pipefail

    if [[ -n "$({{ compose }} ps --quiet {{ service }})" ]]; then
        exec {{ compose }} exec {{ service }} "$@"
    else
        exec {{ compose }} run --rm {{ service }} "$@"
    fi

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

# Run dajgno checks
[group('tests')]
[no-exit-message]
django_checks:
    @just _web python manage.py check

# Run unit tests
[group('tests')]
[no-exit-message]
unit:
    @just _web pytest

# Remove cache dirs
[group('dev')]
remove_cache:
    rm -rf .ruff_cache
    rm -rf .mypy_cache
    rm -rf .pytest_cache
    rm -rf .ipython

# Run all type checkers
[group('type-check')]
type-check:
    uv run mypy . --show-traceback
    uv run pyrefly check --remove-unused-ignores

# Start dev server (pass compose flags, e.g. `just run -d`)
[group('server')]
run *args='':
    {{ compose }} up {{ args }}

# Manage Django
[group('server')]
manage *args:
    @just _web python manage.py "$@"

# Run interactive shell
[group('server')]
shell *args:
    @just _web python manage.py shell "$@"

# Apply migrations
[group('db')]
migrate *args:
    @just _web python manage.py migrate "$@"

# Create migrations
[group('db')]
make-migrations *args:
    @just _web python manage.py makemigrations "$@" --lint
