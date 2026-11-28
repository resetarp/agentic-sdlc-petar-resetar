"""Smoke test: proves pytest is installed and collects tests in the Docker image.

Remove once real kata tests exist (Module 5).
"""

import sys


def test_pytest_runs():
    assert True


def test_python_version_is_3_12():
    assert sys.version_info[:2] == (3, 12)
