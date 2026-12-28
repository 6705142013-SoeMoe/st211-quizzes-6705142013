import pytest

@pytest.mark.xfail(reason="Know bug #123, fix pending")
def test_known_broken_failure():
    assert 1 == 12    # currently broken

@pytest.mark.xfail(reason="Might pass sometimes")
def test_actually_works_now():
    assert 1 == 1    # this will XPASS
    