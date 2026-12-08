"""Tests for config.load_config."""

import pytest

from config import DEV_SECRET, ConfigError, load_config

PROD = {"APP_ENV": "production", "SECRET_KEY": "a-very-long-secret-value"}


def test_defaults():
    cfg = load_config({})
    assert cfg.app_env == "development"
    assert cfg.port == 8000
    assert cfg.database_path == "events.db"
    assert cfg.log_level == "INFO"
    assert cfg.secret_key == DEV_SECRET


def test_reads_every_setting():
    env = {**PROD, "PORT": "9090", "DATABASE_PATH": "/data/x.db", "LOG_LEVEL": "debug"}
    cfg = load_config(env)
    assert (cfg.app_env, cfg.port, cfg.database_path, cfg.log_level) == (
        "production",
        9090,
        "/data/x.db",
        "DEBUG",
    )
    assert cfg.secret_key == PROD["SECRET_KEY"]


def test_app_env_is_case_insensitive():
    assert load_config({"APP_ENV": " Test "}).app_env == "test"


@pytest.mark.parametrize("value", ["staging", "prod", ""])
def test_bad_app_env(value):
    with pytest.raises(ConfigError, match="APP_ENV"):
        load_config({"APP_ENV": value})


@pytest.mark.parametrize("value", ["0", "65536", "eighty", "-1", "80.5"])
def test_bad_port(value):
    with pytest.raises(ConfigError, match="PORT"):
        load_config({"PORT": value})


def test_port_limits_are_allowed():
    assert load_config({"PORT": "1"}).port == 1
    assert load_config({"PORT": "65535"}).port == 65535


def test_bad_log_level():
    with pytest.raises(ConfigError, match="LOG_LEVEL"):
        load_config({"LOG_LEVEL": "LOUD"})


def test_blank_database_path():
    with pytest.raises(ConfigError, match="DATABASE_PATH"):
        load_config({"DATABASE_PATH": "  "})


@pytest.mark.parametrize("secret", [None, "", "too-short"])
def test_production_requires_a_real_secret(secret):
    env = {"APP_ENV": "production"}
    if secret is not None:
        env["SECRET_KEY"] = secret
    with pytest.raises(ConfigError, match="SECRET_KEY"):
        load_config(env)


def test_development_keeps_a_given_secret():
    assert load_config({"SECRET_KEY": "mine"}).secret_key == "mine"


def test_secret_never_appears_in_repr():
    cfg = load_config(PROD)
    assert PROD["SECRET_KEY"] not in repr(cfg)
    assert PROD["SECRET_KEY"] not in str(cfg)


def test_config_cannot_be_changed():
    cfg = load_config({})
    with pytest.raises(AttributeError):
        cfg.port = 1
