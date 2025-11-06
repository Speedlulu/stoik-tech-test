from datetime import datetime
from uuid import UUID

from psycopg import Connection


__all__ = ("UrlRepository",)


class UrlRepository:
    @staticmethod
    def create_url(
        connection: Connection,
        url: str,
        shake256_digest: int,
    ) -> tuple[UUID, str]:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    WITH input_rows(shake256_digest, original_url) AS (
                        VALUES(%s, %s)
                    ),
                    ins AS (
                        INSERT INTO url (shake256_digest, original_url)
                        SELECT * FROM input_rows
                        ON CONFLICT (shake256_digest) DO NOTHING
                        RETURNING id, datetime_creation
                    )
                    SELECT id, datetime_creation
                    FROM ins
                    UNION ALL
                    SELECT u.id, u.datetime_creation
                    FROM input_rows
                    JOIN url u USING (shake256_digest);
                    """,
                    (shake256_digest, url),
                )
                return cursor.fetchone()

    @staticmethod
    def get_url(
        connection: Connection,
        shake256_digest: int,
    ) -> tuple[UUID, datetime, str]:
        with connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT id, datetime_creation, original_url
                    FROM url
                    WHERE shake256_digest = %s
                    """,
                    (shake256_digest,),
                )
                return cursor.fetchone()
