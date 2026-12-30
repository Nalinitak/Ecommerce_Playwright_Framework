# Run all test cases
pytest -v

# Run only login tests
pytest tests/test_login.py -v

# Run with browser visible
pytest tests/test_login.py -v --headed

# Run with print statements visible
pytest tests/test_login.py -v -s

# Run with browser visible and print statements
pytest tests/test_login.py -v -s --headed