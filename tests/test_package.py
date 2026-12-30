"""Tests for the Wayline package."""

from importlib.metadata import version

import wayline


def test_version_is_defined():
    """Ensure the package exposes a non-empty version string."""
    assert isinstance(wayline.__version__, str)
    assert wayline.__version__.strip()


def test_version_matches_metadata():
    """Ensure the package version matches installed metadata."""
    assert wayline.__version__ == version("wayline")
