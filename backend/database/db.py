import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


if __name__ == "__main__":
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT DATABASE()")
        print("Database:", cursor.fetchone()[0])

        cursor.execute("SHOW TABLES")
        print("Tables:", cursor.fetchall())

        print("ClaimGuard AI Database Connected Successfully!")
    finally:
        cursor.close()
        conn.close()
