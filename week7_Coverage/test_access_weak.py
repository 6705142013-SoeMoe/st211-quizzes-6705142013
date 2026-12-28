from access import check_access

def test_admin_active():
    assert check_access("admin", True) == "granted"

def test_user_inactive():
    assert check_access("user", False) == "denied"

# pytest --cov=access --cov-report=term-missing test_access_weak.py
# pytest --cov=access --cov-branch --cov-report=term-missing test_access_weak.py