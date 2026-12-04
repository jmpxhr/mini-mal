from typing import override

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    first_name = None  # type: ignore[assignment]
    last_name = None  # type: ignore[assignment]

    @override
    def get_full_name(self) -> str:
        return self.username

    @override
    def get_short_name(self) -> str:
        return self.username
