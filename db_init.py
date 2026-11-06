import sqlite3
import os
import hashlib
import secrets
from app_config import get_database_path


def _ensure_column(cursor, table_name, column_name, column_definition):
    """Add a column when an older database file is missing it."""
    cursor.execute(f'PRAGMA table_info({table_name})')
    existing_columns = [column[1] for column in cursor.fetchall()]
    if column_name not in existing_columns:
        cursor.execute(
            f'ALTER TABLE {table_name} ADD COLUMN {column_name} {column_definition}'
        )


def _remove_legacy_staff_attachment_columns(cursor):
    """Remove discontinued certificate/report data while preserving staff records."""
    cursor.execute('PRAGMA table_info(Staff)')
    columns = {column[1] for column in cursor.fetchall()}
    if not {'grama_certificate', 'police_report'} & columns:
        return

    cursor.execute('''
        CREATE TABLE Staff_rebuilt (
            id VARCHAR(10) PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            photo BLOB,
            gender VARCHAR(10),
            department VARCHAR(50) NOT NULL,
            address VARCHAR(200),
            contact_number VARCHAR(15),
            email VARCHAR(100),
            salary INT,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    cursor.execute('''
        INSERT INTO Staff_rebuilt
            (id, name, photo, gender, department, address, contact_number, email, salary, created_date)
        SELECT id, name, photo, gender, department, address, contact_number, email, salary, created_date
        FROM Staff
    ''')
    cursor.execute('DROP TABLE Staff')
    cursor.execute('ALTER TABLE Staff_rebuilt RENAME TO Staff')


def _hash_legacy_customer_passwords(cursor):
    """Upgrade existing local plaintext passwords without changing login access."""
    for customer_id, password in cursor.execute('SELECT id, password FROM Login').fetchall():
        if password.startswith('pbkdf2_sha256$'):
            continue
        salt = secrets.token_hex(16)
        digest = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 310000).hex()
        cursor.execute('UPDATE Login SET password=? WHERE id=?',
                       (f'pbkdf2_sha256$310000${salt}${digest}', customer_id))

def initialize_database():
    """Initialize the database with all required tables"""
    
    # Create connection
    DB_NAME = get_database_path()
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # Create Login table for customers
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Login (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            email TEXT UNIQUE,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Packages table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Packages (
            id VARCHAR(10) PRIMARY KEY,
            name VARCHAR(30) NOT NULL,
            cost_per_person INT NOT NULL,
            description VARCHAR(100),
            complementary VARCHAR(30)
        )
    ''')
    
    # Create Reservations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Reservations (
            id VARCHAR(10) PRIMARY KEY,
            full_name VARCHAR(100) NOT NULL,
            email VARCHAR(100),
            mobile VARCHAR(15),
            reservation_date DATE,
            no_of_pax INT,
            total_cost DECIMAL(10,2),
            customer_username VARCHAR(100),
            package_id VARCHAR(10),
            package_name VARCHAR(100),
            package_cost DECIMAL(10,2),
            status VARCHAR(20) DEFAULT 'Pending',
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create Staff table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Staff (
            id VARCHAR(10) PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            photo BLOB,
            gender VARCHAR(10),
            department VARCHAR(50) NOT NULL,
            address VARCHAR(200),
            contact_number VARCHAR(15),
            email VARCHAR(100),
            salary INT,
            created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Create User Settings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS UserSettings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            language VARCHAR(20) DEFAULT 'English',
            theme VARCHAR(20) DEFAULT 'Light',
            notifications INT DEFAULT 1
        )
    ''')

    # Support databases that were created before all assignment fields existed.
    _ensure_column(cursor, 'Login', 'email', 'TEXT')
    _ensure_column(cursor, 'Login', 'created_date', 'TIMESTAMP')
    _hash_legacy_customer_passwords(cursor)

    _ensure_column(cursor, 'Packages', 'description', 'VARCHAR(100)')
    _ensure_column(cursor, 'Packages', 'complementary', 'VARCHAR(30)')

    _ensure_column(cursor, 'Reservations', 'status', "VARCHAR(20) DEFAULT 'Pending'")
    _ensure_column(cursor, 'Reservations', 'created_date', 'TIMESTAMP')
    _ensure_column(cursor, 'Reservations', 'customer_username', 'VARCHAR(100)')
    _ensure_column(cursor, 'Reservations', 'package_id', 'VARCHAR(10)')
    _ensure_column(cursor, 'Reservations', 'package_name', 'VARCHAR(100)')
    _ensure_column(cursor, 'Reservations', 'package_cost', 'DECIMAL(10,2)')
    # Preserve access to legacy reservations when their email matches a customer account.
    cursor.execute('''UPDATE Reservations
                      SET customer_username = (SELECT username FROM Login WHERE Login.email = Reservations.email)
                      WHERE customer_username IS NULL AND email IS NOT NULL''')

    _ensure_column(cursor, 'Staff', 'photo', 'BLOB')
    _ensure_column(cursor, 'Staff', 'gender', 'VARCHAR(10)')
    _ensure_column(cursor, 'Staff', 'department', 'VARCHAR(50)')
    _ensure_column(cursor, 'Staff', 'address', 'VARCHAR(200)')
    _ensure_column(cursor, 'Staff', 'contact_number', 'VARCHAR(15)')
    _ensure_column(cursor, 'Staff', 'email', 'VARCHAR(100)')
    _ensure_column(cursor, 'Staff', 'salary', 'INT')
    _ensure_column(cursor, 'Staff', 'created_date', 'TIMESTAMP')
    _remove_legacy_staff_attachment_columns(cursor)

    _ensure_column(cursor, 'UserSettings', 'notifications', 'INT DEFAULT 1')
    
    conn.commit()
    
    # Insert default package data if not exists
    try:
        packages = [
            ('P001', 'Luxury Suite', 5000, 'Luxury accommodation with premium amenities', 'Breakfast & Dinner'),
            ('P002', 'Business Package', 3500, 'Ideal for business travelers', 'Breakfast'),
            ('P003', 'Family Bundle', 2500, 'Perfect for family vacations', 'Breakfast & Dinner'),
            ('P004', 'Weekend Getaway', 3000, 'Relaxing weekend package', 'Breakfast'),
            ('P005', 'Honeymoon Suite', 6000, 'Romantic getaway package', 'Breakfast & Dinner & Spa'),
            ('P006', 'Corporate Event', 2000, 'For corporate meetings and events', 'Meeting room & Coffee'),
            ('P007', 'Adventure Package', 4000, 'Adventure and outdoor activities included', 'All meals & Activities'),
            ('P008', 'Budget Stay', 1500, 'Economy room package', 'Breakfast'),
            ('P009', 'Festival Package', 3500, 'Special festival pricing', 'Breakfast & Dinner'),
            ('P010', 'Annual Retreat', 4500, 'Extended stay discount', 'All meals')
        ]
        
        for pkg_id, name, cost, desc, comp in packages:
            cursor.execute('''INSERT OR IGNORE INTO Packages (id, name, cost_per_person, description, complementary) 
                             VALUES (?, ?, ?, ?, ?)''',
                          (pkg_id, name, cost, desc, comp))
        conn.commit()
    except Exception as e:
        print(f"Error inserting package data: {e}")
    
    conn.close()
    if os.name != 'nt':
        os.chmod(DB_NAME, 0o600)
    print("Database initialized successfully!")

if __name__ == "__main__":
    initialize_database()
