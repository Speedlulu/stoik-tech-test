from datetime import datetime

from pydantic import BaseModel, HttpUrl, UUID4


__all__ = ("UrlInputSchema", "UrlSchema",)


class UrlInputSchema(BaseModel):
    url: HttpUrl


class UrlSchema(BaseModel):
    id: UUID4
    datetime_creation: datetime
    orignal_url: HttpUrl
    slug: str
