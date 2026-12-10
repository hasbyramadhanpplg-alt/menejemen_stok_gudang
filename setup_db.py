import getpass
from pathlib import Path
import re

from mysql.connector import Error as MySQLError

from warehouse.config import get_database_config
from warehouse.db import connect
from warehouse.security import hash_password


def main() -> None:
    config = get_database_config()
    try:
        if not re.fullmatch(r"[A-Za-z0-9_]+", config.database):
            raise ValueError("Nama database hanya boleh berisi huruf, angka, dan garis bawah.")
        server = connect(include_database=False)
        cursor = server.cursor()
        cursor.execute(
            f"CREATE DATABASE IF NOT EXISTS `{config.database}` "
            "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
        )
        cursor.close()
        server.close()

        conn = connect()
        cursor = conn.cursor()
        schema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
        for statement in schema.split(";"):
            if statement.strip():
                cursor.execute(statement)
        conn.commit()
        cursor.execute("SELECT COUNT(*) FROM users")
        has_users = cursor.fetchone()[0] > 0
        cursor.close()

        if not has_users:
            print("Buat akun administrator pertama.")
            username = input("Username admin: ").strip()
            full_name = input("Nama lengkap: ").strip()
            if not username or not full_name:
                raise ValueError("Username dan nama lengkap wajib diisi.")
            password = getpass.getpass("Kata sandi (minimal 10 karakter): ")
            password_hash = hash_password(password)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO users (username, full_name, password_hash, role) "
                "VALUES (%s, %s, %s, 'admin')",
                (username, full_name, password_hash),
            )
            conn.commit()
            cursor.close()
            print("Akun administrator berhasil dibuat.")
        conn.close()
        print(f"Database `{config.database}` siap digunakan.")
    except (MySQLError, OSError, ValueError) as error:
        message = f"Gagal menyiapkan database: {error}"
        if isinstance(error, MySQLError) and error.errno == 2003:
            message += (
                f"\n\nMySQL tidak dapat dijangkau di {config.host}:{config.port}."
                "\n1. Buka XAMPP Control Panel dan klik Start pada MySQL."
                "\n2. Pastikan status MySQL menjadi Running."
                "\n3. Jika port MySQL bukan 3306, samakan DB_PORT pada file .env."
                "\n4. Jalankan kembali: python setup_db.py"
            )
        raise SystemExit(message) from None

if __name__ == "__main__":
    main()
