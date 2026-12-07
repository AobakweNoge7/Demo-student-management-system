
from contextlib import contextmanager
import pyodbc

from app.config import get_connection_string


@contextmanager
def open_connection():
    """
    Establish and manage a SQL Server database connection.
    """

    connection = pyodbc.connect(
        get_connection_string(),
        timeout=10
    )

    try:
        yield connection
        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def check_connection():
    """
    Test the database connection and return the database name.
    """

    with open_connection() as connection:

        cursor = connection.cursor()

        cursor.execute("SELECT DB_NAME()")

        database = cursor.fetchone()[0]

        cursor.close()

        return database
