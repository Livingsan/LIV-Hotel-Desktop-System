# LIV Hotel Management System - Technical Documentation

## System Architecture

### Architecture Overview
```
┌─────────────────────────────────────────────────────────────┐
│                   User Interface Layer                       │
│  (Tkinter GUI Forms for Login, Admin, and Customer Menus)   │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│              Business Logic Layer                           │
│  (Database Operations Module - db_operations.py)            │
└──────────────────────┬──────────────────────────────────────┘
                       │
┌──────────────────────▼──────────────────────────────────────┐
│              Data Storage Layer                             │
│  (SQLite Database - HotelDB.db)                             │
└─────────────────────────────────────────────────────────────┘
```

## Module Breakdown

### 1. main.py
**Purpose**: Application entry point and login interface

**Classes:**
- `LoginWindow`: Main login window with authentication
- `RegisterWindow`: Customer registration dialog

**Key Functions:**
- `login()`: Handle user authentication (admin/customer)
- `open_register()`: Open registration window
- `reset_password()`: Require administrator authentication and customer-account matching before reset
- `exit_app()`: Graceful application exit

**Database Calls:**
- `DatabaseOperations.admin_login()`
- `DatabaseOperations.customer_login()`
- `DatabaseOperations.register_customer()`
- `DatabaseOperations.reset_password()`

### 2. db_init.py
**Purpose**: Database initialization and schema creation

**Tables Created:**
```sql
-- Login table for customer credentials
CREATE TABLE Login (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    email TEXT UNIQUE,
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Packages offered by the hotel
CREATE TABLE Packages (
    id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(30) NOT NULL,
    cost_per_person INT NOT NULL,
    description VARCHAR(100),
    complementary VARCHAR(30)
);

-- Customer reservations
CREATE TABLE Reservations (
    id VARCHAR(10) PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(100),
    mobile VARCHAR(15),
    reservation_date DATE,
    no_of_pax INT,
    total_cost DECIMAL(10,2),
    status VARCHAR(20) DEFAULT 'Pending',
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Staff management
CREATE TABLE Staff (
    id VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    photo BLOB,
    gender VARCHAR(10),
    department VARCHAR(50) NOT NULL,
    address VARCHAR(200),
    contact_number VARCHAR(15),
    email VARCHAR(100),
    salary INT,
    grama_certificate BLOB,
    police_report BLOB,
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User preferences
CREATE TABLE UserSettings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    language VARCHAR(20) DEFAULT 'English',
    theme VARCHAR(20) DEFAULT 'Light',
    notifications INT DEFAULT 1
);
```

**Functions:**
- `initialize_database()`: Creates all tables and inserts default data
- Pre-inserts 3 customer accounts
- Pre-inserts 10 package records

### 3. db_operations.py
**Purpose**: All database operations and business logic

**Class: DatabaseOperations**

#### Login Operations
```python
admin_login(username, password) → bool
customer_login(username, password) → bool
register_customer(username, email, password) → (bool, str)
reset_password(admin_username, admin_password, username, email, new_password) → (bool, str)
```

#### Reservation Operations
```python
create_reservation(res_id, full_name, email, mobile, res_date, no_of_pax, total_cost) → (bool, str)
get_reservation(res_id) → tuple
update_reservation(res_id, ...) → (bool, str)
delete_reservation(res_id) → (bool, str)
cancel_reservation(res_id) → (bool, str)
get_all_reservations() → list
```

#### Package Operations
```python
get_all_packages() → list
search_packages(search_term) → list
create_package(pkg_id, name, cost, description, complementary) → (bool, str)
update_package(pkg_id, ...) → (bool, str)
delete_package(pkg_id) → (bool, str)
```

#### Staff Operations
```python
create_staff(staff_id, name, gender, department, address, contact, email, photo, grama_certificate, police_report) → (bool, str)
get_staff(staff_id) → tuple
update_staff(staff_id, ..., photo, grama_certificate, police_report) → (bool, str)
delete_staff(staff_id) → (bool, str)
get_all_staff() → list
search_staff_by_name(name) → list
```

#### Settings Operations
```python
save_settings(username, language, theme, notifications) → (bool, str)
get_settings(username) → (str, str, int)
calculate_total_cost(no_of_pax) → int
```

#### Cost Calculation Algorithm
```python
def calculate_total_cost(no_of_pax):
    if no_of_pax <= 15:
        rate = 3000
    elif no_of_pax <= 25:
        rate = 2500
    elif no_of_pax <= 50:
        rate = 1500
    else:
        rate = 1000
    return no_of_pax * rate
```

### 4. admin_menu.py
**Purpose**: Admin main menu interface

**Class: AdminMenuWindow**

**Features:**
- Welcome message with admin username
- Two main buttons: Manage Packages, Manage Staff
- Logout functionality

**Window Management:**
- Hides/Shows main window when opening subwindows
- Uses `self.withdraw()` and `self.deiconify()`

### 5. customer_menu.py
**Purpose**: Customer main menu interface

**Class: CustomerMenuWindow**

**Features:**
- Welcome message with customer username
- Three main buttons: View Packages, Manage Reservations, Settings
- Logout functionality

### 6. manage_reservations.py
**Purpose**: Complete reservation management system

**Class: ManageReservationsWindow**

**GUI Elements:**
- Input fields for all reservation details
- Treeview widget to display all reservations
- Real-time cost calculation based on pax count
- Double-click to load reservation for editing

**Key Methods:**
```python
create_reservation() → void
update_reservation() → void
cancel_reservation() → void
calculate_cost(event) → void
load_reservations() → void
load_selected_reservation(event) → void
download_reservation() → void (CSV export)
reset_form() → void
```

**Cost Calculation Integration:**
- Event-driven calculation when pax count changes
- Real-time display in read-only cost field
- Validates numeric input

**CSV Download Feature:**
- Exports reservation to CSV file
- User selects save location
- File format: reservation_[ID].csv

### 7. view_packages.py
**Purpose**: Package viewing for customers

**Class: ViewPackagesWindow**

**Features:**
- Display all packages in Treeview
- Search functionality by package name
- Real-time filter as user types
- Clear search option

**Columns Displayed:**
- Package ID
- Package Name
- Cost per Person
- Description
- Complementary

### 8. manage_packages.py
**Purpose**: Package CRUD operations for admin

**Class: ManagePackagesWindow**

**Features:**
- Add new packages
- Edit existing packages (double-click to load)
- Delete packages with confirmation
- Clear all fields button

**Validation:**
- Package ID uniqueness check
- Cost must be numeric
- All fields required

### 9. manage_staff.py
**Purpose**: Staff CRUD operations for admin

**Class: ManageStaffWindow**

**Features:**
- Add staff members
- Edit staff details
- Delete staff records
- Search by name (real-time filter)
- Auto-calculated salary based on department
- Department dropdown with 4 options

**Salary Auto-Generation:**
- Triggered by department selection
- Rates hardcoded in `update_salary()` method
- Salary field is read-only for display only

**Columns Displayed:**
- Staff ID, Name, Gender, Department
- Address, Contact, Email, Salary

### 10. settings.py
**Purpose**: User preferences and settings

**Class: SettingsWindow**

**Settings Available:**
1. **Language**: English, Spanish, French, German, Chinese
2. **Theme**: Light, Dark, Blue
3. **Notifications**: Enable/Disable checkbox

**Persistence:**
- Settings saved to UserSettings table
- Retrieved on next login
- Reset to default option available

## Database Connection Pattern

```python
@staticmethod
def get_connection():
    return sqlite3.connect(DB_NAME)

# Usage Pattern:
conn = DatabaseOperations.get_connection()
cursor = conn.cursor()
try:
    # Execute queries
    cursor.execute(sql_query)
    conn.commit()
except Exception as e:
    print(f"Error: {e}")
finally:
    conn.close()
```

## Error Handling Strategy

### Try-Except Blocks
- All database operations wrapped in try-except
- Returns tuple (success_bool, message_string)
- User-friendly error messages

### Input Validation
- Empty field checks
- Data type validation
- Unique constraint checks (handled by SQLite)
- Date format validation (YYYY-MM-DD)

### GUI Feedback
- Messagebox for errors, warnings, confirmations
- User must acknowledge before continuing

## UI Design Patterns

### Color Scheme
- Background: #f0f0f0 (Light Gray)
- Primary Blue: #1a5490
- Success Green: #4CAF50
- Delete Red: #F44336
- Warning Orange: #FF9800

### Font Hierarchy
- Title: Helvetica 16-20pt Bold
- Labels: Helvetica 10pt Bold
- Regular text: Helvetica 10pt

### Layout Pattern
```
┌─────────────────────────────────────────┐
│           Title                         │
├─────────────────────────────────────────┤
│           Input Frame                   │
│  [Label] [Entry]  [Label] [Entry]       │
├─────────────────────────────────────────┤
│           Button Frame                  │
│  [Button] [Button] [Button] [Button]    │
├─────────────────────────────────────────┤
│           Data Grid (Treeview)          │
│                                         │
│  Columns with horizontal scrollbar      │
│                                         │
└─────────────────────────────────────────┘
```

## Event Binding

### Key Events
```python
# Bind Enter key to login in login window
self.bind('<Return>', lambda e: self.login())

# Bind KeyRelease for cost calculation
self.pax_entry.bind('<KeyRelease>', self.calculate_cost)

# Bind KeyRelease for search filtering
self.search_entry.bind('<KeyRelease>', self.search_packages)
```

### Mouse Events
```python
# Double-click to load data from treeview
self.tree.bind('<Double-1>', self.load_selected_reservation)
```

## Data Flow Examples

### Reservation Creation Flow
```
User Input (Form) 
    ↓
Validation (Check empty, format, type)
    ↓
Cost Calculation (Using pax count)
    ↓
create_reservation() in db_operations.py
    ↓
SQL INSERT into Reservations table
    ↓
Success/Error Message
    ↓
Refresh Treeview
```

### Staff Update Flow
```
Double-click Staff in Treeview
    ↓
load_selected_staff() method
    ↓
Query database for full staff data
    ↓
Populate form fields
    ↓
User modifies fields
    ↓
update_salary() if department changed
    ↓
Click Update button
    ↓
update_staff() in db_operations.py
    ↓
SQL UPDATE Staff table
    ↓
Refresh Treeview
```

## Security Considerations

### Current Implementation
- Administrator credentials are loaded from local environment configuration; no default credentials are included.
- Customer passwords are stored as salted PBKDF2-HMAC-SHA256 hashes.
- Customer password reset requires administrator authentication and matching customer account details.
- The SQLite database is stored in the user's application-data directory; OS account permissions protect the local data file.
- The optional Django application uses Django's password validators and production HTTPS/session-cookie defaults when debug mode is disabled.

### Deployment Limitations
- The desktop application is intended for trusted local use. UI roles are not a security boundary against a person who can run code as the same OS user or access that user's database.
- Do not deploy the Django application until a strong `DJANGO_SECRET_KEY`, deployment hostnames, HTTPS termination, backups, and access controls are configured.

The legacy snippets below are illustrative notes, not additional implemented security features or required pending changes. The current controls and deployment limitations are summarized above.

3. **SQL Queries**: User-provided SQL values are already parameterized in the database operations; no further hardening step is pending.
   ```python
   cursor.execute('SELECT * FROM Login WHERE username=? AND password=?', 
                 (username, password))  # ✓ Safe from SQL injection
   ```

4. **Session Management**: Implement user sessions
   ```python
   self.current_user = {'username': username, 'role': 'admin', 'login_time': time.time()}
   ```

## Performance Optimizations

### Current
- Single SQLite file database
- Indexes on primary keys only
- Full table scans for searches

### Potential Improvements
1. **Database Indexes**
   ```sql
   CREATE INDEX idx_login_username ON Login(username);
   CREATE INDEX idx_staff_department ON Staff(department);
   CREATE INDEX idx_reservations_date ON Reservations(reservation_date);
   ```

2. **Query Optimization**
   ```python
   # Use LIMIT clause for large datasets
   cursor.execute('SELECT * FROM Staff LIMIT 1000')
   ```

3. **Connection Pooling**
   ```python
   from queue import Queue
   connection_pool = Queue(maxsize=5)
   ```

## Testing Recommendations

### Unit Tests
```python
def test_calculate_total_cost():
    assert calculate_total_cost(10) == 30000
    assert calculate_total_cost(20) == 50000
    assert calculate_total_cost(30) == 45000
    assert calculate_total_cost(60) == 60000
```

### Integration Tests
- Test full reservation workflow
- Test staff CRUD operations
- Test package search functionality

### GUI Tests
- Test form validation
- Test error message display
- Test window navigation

## Future Enhancement Roadmap

1. **Phase 2**
   - File upload for staff documents
   - Email notifications
   - Admin reporting dashboard
   - Room management module

2. **Phase 3**
   - Web API for mobile access
   - Advanced analytics
   - Payment gateway integration
   - Billing system

3. **Phase 4**
   - Multi-language UI implementation
   - Theme switching implementation
   - Cloud sync for data
   - Mobile app

## Deployment Checklist

- [ ] Test on Windows 10/11
- [ ] Test on macOS
- [ ] Test on Linux
- [ ] Verify database initialization
- [ ] Test all CRUD operations
- [ ] Test search functionality
- [ ] Test cost calculations
- [ ] Test CSV download
- [ ] Test login with all accounts
- [ ] Test password reset
- [ ] Test registration process
- [ ] Create installer/packager

## Maintenance Guidelines

1. **Backup Database**: Daily backup of HotelDB.db
2. **Monitor Performance**: Track query execution times
3. **Update Dependencies**: Keep Python packages current
4. **Code Reviews**: Regular code quality reviews
5. **Documentation**: Keep documentation in sync with code

---

**Version**: 1.0.0  
**Last Updated**: 2026-06-08  
**Developer**: Software Development Team
