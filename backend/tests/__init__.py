# Test-suite package. Fixtures live in tests/fixtures and should be used from
# test classes (e.g. setUpTestData), never at import time — module import
# happens before the test database is created, so any DB access here fails.
