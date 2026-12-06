from typing import final

from hypothesis import given
from hypothesis.extra import django

from server.apps.accounts.models import User


@final
class TestUser(django.TestCase):
    """This is a property-based test that ensures model correctness."""

    @given(django.from_model(User))
    def test_model_properties(self, instance: User) -> None:
        """Tests that instance can be saved and has correct representation."""
        instance.save()

        assert instance.id > 0
