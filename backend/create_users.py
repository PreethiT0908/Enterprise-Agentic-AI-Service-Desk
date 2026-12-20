
from getpass import getpass
from passlib.context import CryptContext
from db_config import get_db_connection

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

users = [
    ("admin", "Admin"),
    ("support", "Support Engineer"),
    ("employee", "Employee")
]

conn = None
cursor = None

try:
    conn = get_db_connection()
    cursor = conn.cursor()

    for username, role in users:
        print(f"\nSet password for {username}")
        password = getpass("Enter password: ")

        if len(password) < 12:
            raise ValueError(
                "Password must contain at least 12 characters."
            )

        password_hash = pwd_context.hash(password)

        cursor.execute("""
            INSERT INTO users
            (username, password_hash, role)
            VALUES (%s, %s, %s)
            ON CONFLICT (username)
            DO NOTHING
        """, (username, password_hash, role))

    conn.commit()
    print("\nUser account setup completed.")

except Exception as error:
    if conn:
        conn.rollback()
    print("Error:", error)

finally:
    if cursor:
        cursor.close()
    if conn:
        conn.close()
