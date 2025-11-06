from collections.abc import Iterator
from functools import lru_cache
import hashlib
import string

from ..config.settings import get_settings


__all__ = (
    "SlugToUrl",
    "get_slug_to_url_util",
)


class SlugToUrl:
    def __init__(self, alphabet: str, slug_length: int):
        self.alphabet = string.ascii_letters + string.digits
        self.slug_length = slug_length
        self.base = len(self.alphabet)
        self._possibilities: int = self.base ** (self.slug_length - 1)
        self.digest_size = (self._possibilities.bit_length() + 7) // 8
        self._alphabet_map = {
            char: index for index, char in enumerate(alphabet)
        }

    def _int_to_base(self, number: int) -> Iterator[int]:
        if not number:
            return 0

        while number:
            yield (number % self.base)
            number //= self.base

    def int_to_alphabet(self, number: int) -> str:
        _string = ""
        for index in self._int_to_base(number):
            _string = f"{self.alphabet[index]}{_string}"
        return _string

    def slug_to_int(self, slug: str) -> int:
        integer = 0
        for index, char in enumerate(reversed(slug)):
            integer += self._alphabet_map[char] * (self.base**index)
        return integer

    def url_to_int(self, url: str) -> int:
        return int.from_bytes(
            hashlib.shake_256(url.encode("utf-8")).digest(self.digest_size)
        )


@lru_cache
def get_slug_to_url_util() -> SlugToUrl:
    settings = get_settings()
    return SlugToUrl(settings.SLUG_ALPHABET, settings.SLUG_LENGTH)
