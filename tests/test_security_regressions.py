import sqlite3
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
import os
from pathlib import Path
from unittest.mock import patch

import db_operations
from db_operations import DatabaseOperations
from db_init import initialize_database
from manage_reservations import spreadsheet_safe_value


class AdminAssistedPasswordResetTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.database_path = str(Path(self.temp_dir.name) / "test.db")
        connection = sqlite3.connect(self.database_path)
        connection.execute(
            "CREATE TABLE Login (id INTEGER PRIMARY KEY, username TEXT UNIQUE, "
            "password TEXT NOT NULL, email TEXT UNIQUE)"
        )
        connection.commit()
        connection.close()

        self.patches = [
            patch.object(db_operations, "get_database_path", return_value=self.database_path),
            patch.object(db_operations, "ADMIN_USERNAME", "release-test-admin"),
            patch.object(db_operations, "ADMIN_PASSWORD", "release-test-admin-password"),
        ]
        for item in self.patches:
            item.start()
        DatabaseOperations.register_customer("release-test-customer", "customer@example.test", "old-pass")

    def tearDown(self):
        for item in self.patches:
            item.stop()
        self.temp_dir.cleanup()

    def test_password_reset_requires_valid_admin_credentials(self):
        result = DatabaseOperations.reset_password(
            "release-test-admin", "incorrect-password", "release-test-customer",
            "customer@example.test", "new-pass",
        )
        self.assertFalse(result[0])
        self.assertTrue(DatabaseOperations.customer_login("release-test-customer", "old-pass"))
        self.assertFalse(DatabaseOperations.customer_login("release-test-customer", "new-pass"))

    def test_admin_can_reset_password_and_new_password_is_hashed(self):
        result = DatabaseOperations.reset_password(
            "release-test-admin", "release-test-admin-password", "release-test-customer",
            "customer@example.test", "new-pass",
        )
        self.assertTrue(result[0])
        self.assertTrue(DatabaseOperations.customer_login("release-test-customer", "new-pass"))
        connection = sqlite3.connect(self.database_path)
        stored_password = connection.execute(
            "SELECT password FROM Login WHERE username=?", ("release-test-customer",)
        ).fetchone()[0]
        connection.close()
        self.assertTrue(stored_password.startswith("pbkdf2_sha256$"))

    def test_admin_reset_still_requires_matching_customer_email(self):
        result = DatabaseOperations.reset_password(
            "release-test-admin", "release-test-admin-password", "release-test-customer",
            "wrong@example.test", "new-pass",
        )
        self.assertFalse(result[0])
        self.assertTrue(DatabaseOperations.customer_login("release-test-customer", "old-pass"))

    def test_password_reset_rejects_short_passwords(self):
        result = DatabaseOperations.reset_password(
            "release-test-admin", "release-test-admin-password", "release-test-customer",
            "customer@example.test", "short",
        )
        self.assertFalse(result[0])
        self.assertTrue(DatabaseOperations.customer_login("release-test-customer", "old-pass"))

    def test_registration_rejects_short_passwords(self):
        result = DatabaseOperations.register_customer(
            "weak-pass-customer", "weak@example.test", "short"
        )
        self.assertFalse(result[0])


class DatabaseInitializationCompatibilityTests(unittest.TestCase):
    def test_existing_database_schema_and_customer_data_are_preserved(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            database_path = str(Path(temp_dir) / "legacy.db")
            connection = sqlite3.connect(database_path)
            connection.execute(
                "CREATE TABLE Login (id INTEGER PRIMARY KEY, username TEXT UNIQUE, password TEXT)"
            )
            connection.execute(
                "INSERT INTO Login (username, password) VALUES (?, ?)", ("legacy-customer", "legacy-pass")
            )
            connection.commit()
            connection.close()

            with patch.dict(os.environ, {"LIV_HOTEL_DB_PATH": database_path}):
                with redirect_stdout(StringIO()):
                    initialize_database()

            connection = sqlite3.connect(database_path)
            columns = {row[1] for row in connection.execute("PRAGMA table_info(Login)")}
            password = connection.execute(
                "SELECT password FROM Login WHERE username=?", ("legacy-customer",)
            ).fetchone()[0]
            package_count = connection.execute("SELECT COUNT(*) FROM Packages").fetchone()[0]
            connection.close()
            self.assertIn("email", columns)
            self.assertTrue(password.startswith("pbkdf2_sha256$"))
            self.assertEqual(package_count, 10)


class SpreadsheetSafeValueTests(unittest.TestCase):
    def test_formula_prefixes_are_written_as_literal_text(self):
        for value in (
            "=1+1", "  =1+1", "\t@SUM(A1:A2)", "+1+1", "-1+1",
            "\x7f=1+1", "\ufeff=1+1",
        ):
            with self.subTest(value=value):
                self.assertEqual(spreadsheet_safe_value(value), "'" + value)

    def test_non_formulas_and_non_text_values_are_unchanged(self):
        self.assertEqual(spreadsheet_safe_value("Guest name"), "Guest name")
        self.assertEqual(spreadsheet_safe_value(""), "")
        self.assertEqual(spreadsheet_safe_value(123), 123)


if __name__ == "__main__":
    unittest.main()
