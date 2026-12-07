
import os
from pathlib import Path
from dotenv import load_dotenv


# Locate the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load environment variables from the .env file
load_dotenv(PROJECT_ROOT / ".env")


def get_connection_string():
    """
    Construct the SQL Server connection string
    using settings from the .env file.
    """

    # Retrieve database configuration
    driver = os.getenv("DB_DRIVER")
    server = os.getenv("DB_SERVER")
    database = os.getenv("DB_DATABASE")

    trusted_connection = os.getenv(
        "DB_TRUSTED_CONNECTION", "yes"
    )

    encrypt = os.getenv("DB_ENCRYPT", "yes")

    trust_server_certificate = os.getenv(
        "DB_TRUST_SERVER_CERTIFICATE", "yes"
    )

    # Check that required settings exist
    if not driver:
        raise ValueError("DB_DRIVER is missing from .env")

    if not server:
        raise ValueError("DB_SERVER is missing from .env")

    if not database:
        raise ValueError("DB_DATABASE is missing from .env")

    # Construct the connection string
    connection_string = (
        f"DRIVER={{{driver}}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"Trusted_Connection={trusted_connection};"
        f"Encrypt={encrypt};"
        f"TrustServerCertificate={trust_server_certificate};"
    )

    return connection_string
