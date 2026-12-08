"""Load the app's settings from environment variables (the twelve-factor way).

Complete load_config. The tests in test_config.py describe exactly what it must do.
"""

from dataclasses import dataclass, field

ENVIRONMENTS = ("development", "test", "production")
LOG_LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")
DEV_SECRET = "dev-only-not-a-secret"
MIN_SECRET_LENGTH = 16


class ConfigError(ValueError):
    """Raised when a setting is missing or invalid."""


@dataclass(frozen=True)
class Config:
    """All of the app's settings. The secret is left out of repr() so it is never logged."""

    app_env: str
    port: int
    database_path: str
    log_level: str
    secret_key: str = field(repr=False)


def load_config(env):
    """Build a Config from a mapping of environment variables, such as os.environ.

    Raises ConfigError with a clear message if any setting is invalid.
    """
    # TODO: read and check each setting as described in README.md and test_config.py:
    #   APP_ENV, PORT, DATABASE_PATH, LOG_LEVEL, and SECRET_KEY.
    raise NotImplementedError
