from functools import lru_cache

from flask import g
from psycopg import Connection
from psycopg_pool import ConnectionPool

from .config.settings import get_settings


__all__ = ("close_connection", "close_pool", "get_pool", "get_connection")


@lru_cache
def get_pool() -> ConnectionPool:
    settings = get_settings()
    pool = ConnectionPool(
        conninfo=settings.DATABASE_URI.encoded_string(),
        min_size=settings.DATABASE_POOL_MIN_CON,
        max_size=settings.DATABASE_POOL_MAX_CON,
    )
    pool.open()
    return pool


def get_connection() -> Connection:
    if "connection" not in g:
        g.connection = get_pool().getconn()

    return g.connection


def close_connection(_=None):
    connection = g.pop("connection", None)

    if connection is not None:
        get_pool().putconn(connection)


def close_pool():
    get_pool().close()
    get_pool.cache_clear()
