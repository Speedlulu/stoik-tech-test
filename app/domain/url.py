from functools import lru_cache

from psycopg import Connection

from .base import SlugToUrl, get_slug_to_url_util
from ..repositories.url import UrlRepository
from ..schemas.url import UrlSchema


__all__ = (
    "UrlService",
    "get_slug_to_url_util",
)


class UrlService:
    def __init__(self, slug_to_url: SlugToUrl):
        self.slug_to_url = slug_to_url

    def create_short_url(
        self,
        connection: Connection,
        url: str,
    ) -> UrlSchema:
        digest = self.slug_to_url.url_to_int(url)
        slug = self.slug_to_url.int_to_alphabet(digest)

        id_, datetime_creation = UrlRepository.create_url(
            connection,
            url,
            digest,
        )

        return UrlSchema(
            id=id_,
            datetime_creation=datetime_creation,
            orignal_url=url,
            slug=slug,
        )

    def get_long_url(
        self,
        connection: Connection,
        slug: str,
    ) -> UrlSchema | None:
        digest = self.slug_to_url.slug_to_int(slug)
        result = UrlRepository.get_url(
            connection,
            digest,
        )

        if result is None:
            return None

        id_, datetime_creation, original_url = result
        return UrlSchema(
            id=id_,
            datetime_creation=datetime_creation,
            orignal_url=original_url,
            slug=slug,
        )


@lru_cache
def get_url_service() -> UrlService:
    return UrlService(get_slug_to_url_util())
