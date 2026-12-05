from collections.abc import Generator
from typing import Any

import pytest
from zeal import zeal_context


@pytest.fixture(autouse=True)
def _use_zeal() -> Generator[None, Any]:
    with zeal_context():
        yield
