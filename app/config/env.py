import json
import os


__all__ = (
    "get_prefixed_env",
    "DEBUG",
    "ENV_PREFIX",
    "YAML_FILE",
)


ENV_PREFIX = os.getenv("INSTANT_PAYMENT_ENV_PREFIX", "STOIK_")


def get_prefixed_env(
    key: str,
    default: str | None = None,
    *,
    env_prefix: str = ENV_PREFIX,
) -> str | None:
    """
    Get prefixed env var
    """
    return os.getenv(f"{env_prefix}{key}", default=default)


# GENERAL VARS

DEBUG = bool(json.loads(get_prefixed_env("CONF_DEBUG", "false")))

# YAML VARS

YAML_FILE = get_prefixed_env("YAML_FILE")
