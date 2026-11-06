import sqlite3
import os
import hashlib
import hmac
import secrets
from app_config import ADMIN_USERNAME, ADMIN_PASSWORD, get_database_path

class DatabaseOperations:
    """Database operations for Hotel Management System"""

    MIN_CUSTOMER_PASSWORD_LENGTH = 8
    
    SALARY_BY_DEPARTMENT = {
        'maintenance': 45000,
        'kitchen': 50000,
        'housekeeping': 30000,
        'banquets': 60000
    }
    
    @staticmethod
    def get_connection():
        """Get database connection"""
        database_path = get_database_path()
        connection = sqlite3.connect(database_path)
        if os.name != 'nt':
            os.chmod(database_path, 0o600)
        return connection

    @staticmethod
    def _hash_password(password, salt=None):
        """Return a PBKDF2 password hash; passwords are never stored in plaintext."""
        salt = salt or secrets.token_hex(16)
        digest = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 310000).hex()
        return f'pbkdf2_sha256$310000${salt}${digest}'

    @staticmethod
    def _password_matches(stored_password, supplied_password):
        if not stored_password.startswith('pbkdf2_sha256$'):
            return hmac.compare_digest(stored_password, supplied_password), True
        _, iterations, salt, digest = stored_password.split('$', 3)
        candidate = hashlib.pbkdf2_hmac('sha256', supplied_password.encode('utf-8'), salt.encode('utf-8'), int(iterations)).hex()
        return hmac.compare_digest(digest, candidate), False
    
    @staticmethod
    def get_salary_for_department(department):
        """Return the generated salary for a staff department."""
        if not department:
            return 0
        return DatabaseOperations.SALARY_BY_DEPARTMENT.get(department.lower(), 0)
    
    # ============= LOGIN OPERATIONS =============
    
    @staticmethod
    def admin_login(username, password):
        """Verify admin credentials"""
        return bool(ADMIN_USERNAME and ADMIN_PASSWORD and
                    hmac.compare_digest(username, ADMIN_USERNAME) and
                    hmac.compare_digest(password, ADMIN_PASSWORD))
    
    @staticmethod
    def customer_login(username, password):
        """Verify customer credentials"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT id, password FROM Login WHERE username=?', (username,))
            result = cursor.fetchone()
            matches = False
            if result:
                matches, needs_upgrade = DatabaseOperations._password_matches(result[1], password)
                if matches and needs_upgrade:
                    cursor.execute('UPDATE Login SET password=? WHERE id=?',
                                   (DatabaseOperations._hash_password(password), result[0]))
                    conn.commit()
            conn.close()
            return bool(result and matches)
        except Exception as e:
            print(f"Error during customer login: {e}")
            conn.close()
            return False
    
    @staticmethod
    def register_customer(username, email, password):
        """Register a new customer"""
        if len(password) < DatabaseOperations.MIN_CUSTOMER_PASSWORD_LENGTH:
            return False, "Password must be at least 8 characters long."
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('INSERT INTO Login (username, email, password) VALUES (?, ?, ?)',
                          (username, email, DatabaseOperations._hash_password(password)))
            conn.commit()
            conn.close()
            return True, "Registration successful!"
        except sqlite3.IntegrityError as e:
            conn.close()
            if 'username' in str(e):
                return False, "Username already exists!"
            elif 'email' in str(e):
                return False, "Email already exists!"
            return False, "Registration failed!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def reset_password(admin_username, admin_password, username, email, new_password):
        """Reset a password only after administrator authentication and account matching."""
        if not DatabaseOperations.admin_login(admin_username, admin_password):
            return False, "Administrator authentication failed."
        if len(new_password) < DatabaseOperations.MIN_CUSTOMER_PASSWORD_LENGTH:
            return False, "Password must be at least 8 characters long."
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                'UPDATE Login SET password=? WHERE username=? AND email=? COLLATE NOCASE',
                (DatabaseOperations._hash_password(new_password), username, email),
            )
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Password reset successful!"
            else:
                return False, "Unable to verify the account details."
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    # ============= RESERVATION OPERATIONS =============
    
    @staticmethod
    def _next_id(cursor, table, prefix):
        """Generate the next display ID without accepting an ID from the UI."""
        cursor.execute(f"SELECT MAX(CAST(SUBSTR(id, 2) AS INTEGER)) FROM {table} WHERE id LIKE ?", (f'{prefix}%',))
        next_number = (cursor.fetchone()[0] or 0) + 1
        return f"{prefix}{next_number:04d}"

    @staticmethod
    def create_reservation(customer_username, full_name, email, mobile, res_date, package_id, no_of_pax):
        """Create a customer-owned reservation using the current package price."""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute('SELECT name, cost_per_person FROM Packages WHERE id=?', (package_id,))
            package = cursor.fetchone()
            if not package:
                return False, "Selected package was not found."
            package_name, package_cost = package
            reservation_id = DatabaseOperations._next_id(cursor, 'Reservations', 'R')
            total_cost = int(package_cost) * int(no_of_pax)
            cursor.execute('''INSERT INTO Reservations
                (id, customer_username, full_name, email, mobile, reservation_date,
                 package_id, package_name, package_cost, no_of_pax, total_cost)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                (reservation_id, customer_username, full_name, email, mobile, res_date,
                 package_id, package_name, package_cost, no_of_pax, total_cost))
            conn.commit()
            return True, f"Reservation {reservation_id} created successfully!"
        except Exception as e:
            return False, f"Error: {e}"
        finally:
            conn.close()
    
    @staticmethod
    def get_reservation(res_id, customer_username=None):
        """Get reservation details"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, customer_username, full_name, email, mobile, reservation_date,
                       package_id, package_name, package_cost, no_of_pax, total_cost, status, created_date
                FROM Reservations
                WHERE id=? AND (? IS NULL OR customer_username=?)
            ''', (res_id, customer_username, customer_username))
            result = cursor.fetchone()
            conn.close()
            return result
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return None
    
    @staticmethod
    def update_reservation(res_id, customer_username, full_name, email, mobile, res_date, package_id, no_of_pax):
        """Update an owned reservation; package price is captured at update time."""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT name, cost_per_person FROM Packages WHERE id=?', (package_id,))
            package = cursor.fetchone()
            if not package:
                return False, "Selected package was not found."
            package_name, package_cost = package
            total_cost = int(package_cost) * int(no_of_pax)
            cursor.execute('''UPDATE Reservations
                SET full_name=?, email=?, mobile=?, reservation_date=?, package_id=?, package_name=?,
                    package_cost=?, no_of_pax=?, total_cost=?
                WHERE id=? AND (? IS NULL OR customer_username=?)''',
                (full_name, email, mobile, res_date, package_id, package_name, package_cost,
                 no_of_pax, total_cost, res_id, customer_username, customer_username))
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Reservation updated successfully!"
            else:
                return False, "Reservation not found!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def delete_reservation(res_id, customer_username=None):
        """Delete a reservation, enforcing ownership for customer calls."""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM Reservations WHERE id=? AND (? IS NULL OR customer_username=?)',
                           (res_id, customer_username, customer_username))
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Reservation deleted successfully!"
            else:
                return False, "Reservation not found!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def cancel_reservation(res_id, customer_username=None):
        """Cancel a reservation, enforcing ownership for customer calls."""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                "UPDATE Reservations SET status='Cancelled' WHERE id=? AND (? IS NULL OR customer_username=?)",
                (res_id, customer_username, customer_username)
            )
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Reservation cancelled successfully!"
            else:
                return False, "Reservation not found!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def get_all_reservations():
        """Get all reservations"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, customer_username, full_name, email, mobile, reservation_date,
                       package_id, package_name, package_cost, no_of_pax, total_cost, status, created_date
                FROM Reservations
                ORDER BY reservation_date DESC, id
            ''')
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return []

    @staticmethod
    def get_customer_reservations(customer_username):
        """Return only reservations owned by the authenticated customer."""
        conn = DatabaseOperations.get_connection()
        try:
            return conn.execute('''SELECT id, customer_username, full_name, email, mobile, reservation_date,
                package_id, package_name, package_cost, no_of_pax, total_cost, status, created_date
                FROM Reservations WHERE customer_username=? ORDER BY reservation_date DESC, id''',
                (customer_username,)).fetchall()
        finally:
            conn.close()

    @staticmethod
    def update_reservation_status(res_id, status):
        """Allow administrators to set a reservation status."""
        if status not in ('Pending', 'Confirmed', 'Cancelled', 'Completed'):
            return False, "Invalid reservation status."
        conn = DatabaseOperations.get_connection()
        try:
            result = conn.execute('UPDATE Reservations SET status=? WHERE id=?', (status, res_id))
            conn.commit()
            return (True, "Reservation status updated.") if result.rowcount else (False, "Reservation not found!")
        finally:
            conn.close()
    
    # ============= PACKAGE OPERATIONS =============
    
    @staticmethod
    def get_all_packages():
        """Get all packages"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, name, cost_per_person, description, complementary
                FROM Packages
                ORDER BY id
            ''')
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return []
    
    @staticmethod
    def search_packages(search_term):
        """Search packages by name"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, name, cost_per_person, description, complementary
                FROM Packages
                WHERE name LIKE ?
                ORDER BY id
            ''', (f'%{search_term}%',))
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return []
    
    @staticmethod
    def create_package(name, cost, description, complementary):
        """Create a package with a system-generated ID."""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            pkg_id = DatabaseOperations._next_id(cursor, 'Packages', 'P')
            cursor.execute('''INSERT INTO Packages (id, name, cost_per_person, description, complementary)
                             VALUES (?, ?, ?, ?, ?)''',
                          (pkg_id, name, cost, description, complementary))
            conn.commit()
            conn.close()
            return True, f"Package {pkg_id} created successfully!"
        except sqlite3.IntegrityError:
            conn.close()
            return False, "Package ID already exists!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def update_package(pkg_id, name, cost, description, complementary):
        """Update an existing package"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''UPDATE Packages 
                             SET name=?, cost_per_person=?, description=?, complementary=? 
                             WHERE id=?''',
                          (name, cost, description, complementary, pkg_id))
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Package updated successfully!"
            else:
                return False, "Package not found!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def delete_package(pkg_id):
        """Delete a package"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM Packages WHERE id=?', (pkg_id,))
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Package deleted successfully!"
            else:
                return False, "Package not found!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    # ============= STAFF OPERATIONS =============
    
    @staticmethod
    def create_staff(name, gender, department, address, contact, email, photo=None):
        """Create a staff member with a system-generated ID."""
        salary = DatabaseOperations.get_salary_for_department(department)
        
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            staff_id = DatabaseOperations._next_id(cursor, 'Staff', 'S')
            cursor.execute('''INSERT INTO Staff 
                             (id, name, photo, gender, department, address, contact_number, email, salary)
                             VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                          (staff_id, name, photo, gender, department, address, contact, email, salary))
            conn.commit()
            conn.close()
            return True, f"Staff {staff_id} created successfully! Salary: Rs.{salary}"
        except sqlite3.IntegrityError:
            conn.close()
            return False, "Staff ID already exists!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def get_staff(staff_id):
        """Get staff details"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, name, photo, gender, department, address, contact_number,
                       email, salary, created_date
                FROM Staff
                WHERE id=?
            ''', (staff_id,))
            result = cursor.fetchone()
            conn.close()
            return result
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return None
    
    @staticmethod
    def update_staff(staff_id, name, gender, department, address, contact, email, photo=None):
        """Update staff details"""
        salary = DatabaseOperations.get_salary_for_department(department)
        
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''UPDATE Staff 
                             SET name=?, photo=?, gender=?, department=?, address=?,
                                 contact_number=?, email=?, salary=?
                             WHERE id=?''',
                          (name, photo, gender, department, address, contact, email, salary, staff_id))
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Staff updated successfully!"
            else:
                return False, "Staff not found!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def delete_staff(staff_id):
        """Delete a staff member"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('DELETE FROM Staff WHERE id=?', (staff_id,))
            conn.commit()
            affected_rows = cursor.rowcount
            conn.close()
            
            if affected_rows > 0:
                return True, "Staff deleted successfully!"
            else:
                return False, "Staff not found!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def get_all_staff():
        """Get all staff members"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, name, photo, gender, department, address, contact_number,
                       email, salary, created_date
                FROM Staff
                ORDER BY id
            ''')
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return []
    
    @staticmethod
    def search_staff_by_name(name):
        """Search staff by name"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                SELECT id, name, photo, gender, department, address, contact_number,
                       email, salary, created_date
                FROM Staff
                WHERE name LIKE ?
                ORDER BY id
            ''', (f'%{name}%',))
            results = cursor.fetchall()
            conn.close()
            return results
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return []
    
    # ============= SETTINGS OPERATIONS =============
    
    @staticmethod
    def save_settings(username, language='English', theme='Light', notifications=1):
        """Save user settings"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''INSERT INTO UserSettings (username, language, theme, notifications) 
                             VALUES (?, ?, ?, ?)
                             ON CONFLICT(username) DO UPDATE SET
                                language=excluded.language,
                                theme=excluded.theme,
                                notifications=excluded.notifications''',
                          (username, language, theme, int(bool(notifications))))
            conn.commit()
            conn.close()
            return True, "Settings saved successfully!"
        except Exception as e:
            conn.close()
            return False, f"Error: {e}"
    
    @staticmethod
    def get_settings(username):
        """Get user settings"""
        conn = DatabaseOperations.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('SELECT language, theme, notifications FROM UserSettings WHERE username=?', 
                          (username,))
            result = cursor.fetchone()
            conn.close()
            return result if result else ('English', 'Light', 1)
        except Exception as e:
            conn.close()
            print(f"Error: {e}")
            return ('English', 'Light', 1)
    
    @staticmethod
    def calculate_total_cost(no_of_pax, cost_per_person=None):
        """Calculate total cost based on number of pax"""
        if no_of_pax <= 0:
            return 0
        
        if no_of_pax <= 15:
            rate = 3000
        elif no_of_pax <= 25:
            rate = 2500
        elif no_of_pax <= 50:
            rate = 1500
        else:
            rate = 1000
        
        return no_of_pax * rate
