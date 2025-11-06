from flask import Blueprint, jsonify, request
from werkzeug.exceptions import BadRequest, NotFound

from ..config.settings import get_settings
from ..domain.url import get_url_service
from ..db import get_connection
from ..schemas.url import UrlInputSchema


__all__ = ("blueprint",)


blueprint = Blueprint("url", __name__)


@blueprint.post("/")
def create_short_url():
    body = UrlInputSchema.model_validate(request.json)

    connection = get_connection()
    url_service = get_url_service()

    result = url_service.create_short_url(
        connection,
        body.url.encoded_string(),
    )

    return jsonify(result.model_dump(mode="json"))


@blueprint.get("/<slug>")
def get_long_url(slug: str):
    slug_length = get_settings().SLUG_LENGTH
    if len(slug) != slug_length:
        raise BadRequest(f"Slug should be {slug_length} characters long")

    connection = get_connection()
    url_service = get_url_service()

    result = url_service.get_long_url(connection, slug)

    if result is None:
        raise NotFound(description=f"No such slug {slug}")

    return jsonify(result.model_dump(mode="json"))
