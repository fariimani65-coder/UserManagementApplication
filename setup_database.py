import sqlite3
import bcrypt

DATABASE_NAME = "UserManagement.db"

def setup():
    with sqlite3.connect(DATABASE_NAME) as connection:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS User (
                id         INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT    NOT NULL,
                last_name  TEXT    NOT NULL,
                username   TEXT    NOT NULL UNIQUE,
                password   TEXT    NOT NULL,
                status     INTEGER NOT NULL DEFAULT 2,
                role_id    INTEGER NOT NULL DEFAULT 2
            );
        """)

        # Create default admin account (username: admin, password: admin123)
        admin_password = bcrypt.hashpw("admin123".encode(), bcrypt.gensalt()).decode()
        try:
            cursor.execute(
                "INSERT INTO User (first_name, last_name, username, password, status, role_id) VALUES (?, ?, ?, ?, ?, ?)",
                ("Admin", "User", "admin", admin_password, 1, 1)
            )
            print("Default admin account created (username: admin, password: admin123)")
        except sqlite3.IntegrityError:
            print("Admin account already exists, skipping.")

        connection.commit()
        print("Database setup complete!")

if __name__ == "__main__":
    setup()
