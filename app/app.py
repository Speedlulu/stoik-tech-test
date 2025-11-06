from functools import partial
from http import HTTPStatus
from typing import Any

from flask import Flask, jsonify
from pydantic import ValidationError
from werkzeug.exceptions import (
    HTTPException,
    UnprocessableEntity,
    default_exceptions,
)

from .db import close_connection
from .routes.url import blueprint as url_blueprint


app = Flask(__name__)

app.teardown_appcontext(close_connection)

app.register_blueprint(url_blueprint)


def _error_handler(
    exc: HTTPException,
    error: Exception,
) -> tuple[dict[str, Any], int]:
    return jsonify(error=exc.description, text=str(error)), exc.code


for code, exc_ in default_exceptions.items():
    app.register_error_handler(code, partial(_error_handler, exc_))


@app.errorhandler(ValidationError)
def _error_handler_pydantic(error: ValidationError):
    return jsonify(
        error=UnprocessableEntity.description, content=error.errors()
    ), HTTPStatus.UNPROCESSABLE_ENTITY
