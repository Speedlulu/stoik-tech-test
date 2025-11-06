from functools import lru_cache
import string

from pydantic import MariaDBDsn, MySQLDsn, PostgresDsn
from pydantic_settings import (
    BaseSettings,
    PydanticBaseSettingsSource,
    SettingsConfigDict,
    YamlConfigSettingsSource,
)

from .env import ENV_PREFIX, YAML_FILE


__all__ = ("Settings", "get_settings")


class Settings(BaseSettings):
    """
    Configuration for app
    """

    # pylint:disable=invalid-name
    model_config = SettingsConfigDict(
        env_prefix=ENV_PREFIX,
        frozen=True,
        yaml_file=YAML_FILE,
    )

    @classmethod
    def settings_customise_sources(  # pylint:disable=too-many-arguments
        cls,
        settings_cls: type[BaseSettings],
        init_settings: PydanticBaseSettingsSource,
        env_settings: PydanticBaseSettingsSource,
        dotenv_settings: PydanticBaseSettingsSource,
        file_secret_settings: PydanticBaseSettingsSource,
    ) -> tuple[PydanticBaseSettingsSource, ...]:
        return (
            init_settings,
            YamlConfigSettingsSource(settings_cls),
            env_settings,
        )

    DATABASE_URI: MariaDBDsn | MySQLDsn | PostgresDsn
    DATABASE_POOL_MIN_CON: int = 2
    DATABASE_POOL_MAX_CON: int = 3

    SLUG_ALPHABET: str = string.ascii_letters + string.digits
    SLUG_LENGTH: int = 6


@lru_cache
def get_settings() -> Settings:
    """
    Return and cache settings
    """
    return Settings()
