"""Load the app's settings from environment variables (the twelve-factor way)."""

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
    app_env = env.get("APP_ENV", "development").strip().lower()
    if app_env not in ENVIRONMENTS:
        raise ConfigError(f"APP_ENV must be one of {', '.join(ENVIRONMENTS)}, not {app_env!r}.")

    port_text = env.get("PORT", "8000").strip()
    if not port_text.isdigit() or not 1 <= int(port_text) <= 65535:
        raise ConfigError(f"PORT must be a whole number from 1 to 65535, not {port_text!r}.")

    database_path = env.get("DATABASE_PATH", "events.db").strip()
    if not database_path:
        raise ConfigError("DATABASE_PATH cannot be blank.")

    log_level = env.get("LOG_LEVEL", "INFO").strip().upper()
    if log_level not in LOG_LEVELS:
        raise ConfigError(f"LOG_LEVEL must be one of {', '.join(LOG_LEVELS)}, not {log_level!r}.")

    secret_key = env.get("SECRET_KEY", "")
    if app_env == "production":
        if len(secret_key) < MIN_SECRET_LENGTH:
            raise ConfigError(
                f"SECRET_KEY must be set to at least {MIN_SECRET_LENGTH} characters in production."
            )
    elif not secret_key:
        secret_key = DEV_SECRET

    return Config(app_env, int(port_text), database_path, log_level, secret_key)
