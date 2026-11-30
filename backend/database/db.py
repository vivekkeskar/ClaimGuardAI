import os
import certifi
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():

    config = {
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "database": os.getenv("DB_NAME"),
        "connection_timeout": 15
    }

    if os.getenv("DB_SSL", "false").lower() == "true":
        config.update({
            "ssl_disabled": False,
            "ssl_ca": certifi.where(),
            "ssl_verify_cert": True,
            "ssl_verify_identity": True,
            "use_pure": True
        })

    return mysql.connector.connect(**config)


if __name__ == "__main__":

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT DATABASE()")
        print("Database:", cursor.fetchone()[0])

        cursor.execute("SHOW TABLES")
        print("Tables:", cursor.fetchall())

        cursor.execute("SHOW SESSION STATUS LIKE 'Ssl_cipher'")
        cipher = cursor.fetchone()

        print("SSL/TLS:", "Enabled" if cipher and cipher[1] else "Disabled")

        print("ClaimGuard AI Database Connected Successfully!")

    finally:
        cursor.close()
        conn.close()
