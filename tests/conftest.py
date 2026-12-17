import pytest

@pytest.fixture
def config():
    """A typical valid config; each test can change what it needs."""
    return {"users": 50, "ramp": 60}
