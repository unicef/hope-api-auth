import pytest
from tests.factories.auth import APITokenFactory

from hope_api_auth.models import APIToken


@pytest.mark.django_db
def test_user():
    token = APITokenFactory()
    assert str(token).startswith("Token")


def test_generate_key():
    key = APIToken.generate_key()

    assert isinstance(key, str)
    assert len(key) == 40
    int(key, 16)
    assert key == key.lower()
    assert APIToken.generate_key() != key
