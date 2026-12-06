import pytest
from django_test_migrations.migrator import Migrator

from server.apps.accounts.urls import app_name


def test_initial0001(migrator: Migrator) -> None:
    """Tests the initial migration forward application."""
    old_state = migrator.apply_initial_migration((app_name, None))
    with pytest.raises(LookupError):
        # This model does not exist before this migration:
        old_state.apps.get_model(app_name, 'User')

    new_state = migrator.apply_tested_migration((app_name, '0001_initial'))
    model = new_state.apps.get_model(app_name, 'User')

    assert model.objects.create(username='admin', password='test')  # ruff: ignore[hardcoded-password-func-arg]
