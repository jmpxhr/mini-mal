import os


def test_env() -> None:
    assert os.environ['DJANGO_ENV'] == 'test'
