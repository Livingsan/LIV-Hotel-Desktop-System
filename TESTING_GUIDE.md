# LIV Hotel Management System - Features & Testing Guide

## Complete Feature List

### ✅ COMPLETED FEATURES

#### 1. LOGIN SYSTEM
- [x] Admin login with locally configured environment credentials
- [x] Customer login with database verification
- [x] New customer registration with email validation
- [x] Password reset for customers
- [x] Exit option from login screen
- [x] Two account types: Admin and Customer

#### 2. MAIN MENU FORMS

**Admin Menu:**
- [x] Welcome message with username
- [x] Manage Packages button
- [x] Manage Staff button
- [x] Logout button
- [x] Proper navigation between windows

**Customer Menu:**
- [x] Welcome message with username
- [x] View Packages button
- [x] Manage Reservations button
- [x] Settings & Preferences button
- [x] Logout button
- [x] Proper navigation between windows

#### 3. MANAGE RESERVATIONS (Customer)
- [x] Create new reservation with ID, name, email, mobile
- [x] Reservation date input (YYYY-MM-DD format)
- [x] Number of pax input field
- [x] Dynamic total cost calculation based on pax
- [x] Cost calculation rules:
  - [x] ≤ 15 pax: Rs.3000 per person
  - [x] ≤ 25 pax: Rs.2500 per person
  - [x] ≤ 50 pax: Rs.1500 per person
  - [x] > 50 pax: Rs.1000 per person
- [x] Four CRUD buttons: Create, Edit, Delete, Reset
- [x] Download reservation as CSV file
- [x] View all reservations in data grid
- [x] Double-click to load reservation for editing
- [x] Data validation for all fields

#### 4. VIEW PACKAGES (Customer)
- [x] Display all packages in data grid
- [x] Search functionality with real-time filtering
- [x] Display columns: ID, Name, Cost, Description, Complementary
- [x] 10 pre-loaded sample packages
- [x] Search box with Clear option
- [x] Search by package name

#### 5. MANAGE PACKAGES (Admin)
- [x] Add new package with ID, Name, Cost, Description, Complementary
- [x] Edit existing packages
- [x] Delete packages
- [x] Clear all form fields
- [x] View all packages in data grid
- [x] Double-click to load package for editing
- [x] Unique ID constraint
- [x] Data validation

#### 6. MANAGE STAFF (Admin)
- [x] Add staff with ID, Name, Gender, Department, Address, Contact, Email
- [x] Auto-calculated salary based on department:
  - [x] Maintenance: Rs.45000
  - [x] Kitchen: Rs.50000
  - [x] Housekeeping: Rs.30000
  - [x] Banquets: Rs.60000
- [x] Edit staff details
- [x] Delete staff records
- [x] Search staff by name with real-time filtering
- [x] Department dropdown selector
- [x] Gender dropdown selector
- [x] Data grid display with all staff information
- [x] Double-click to load staff for editing
- [x] Salary auto-generation on department change

#### 7. DATABASE (SQLite)
- [x] Database name: HotelDB.db
- [x] Tables created:
  - [x] Login (id, username, password, email, created_date)
  - [x] Packages (id, name, cost_per_person, description, complementary)
  - [x] Reservations (id, full_name, email, mobile, reservation_date, no_of_pax, total_cost, status, created_date)
  - [x] Staff (id, name, photo, gender, department, address, contact_number, email, salary, grama_certificate, police_report, created_date)
  - [x] UserSettings (id, username, language, theme, notifications)
- [x] Pre-populated with 3 customer accounts
- [x] Pre-populated with 10 package records
- [x] Proper schema with constraints
- [x] Timestamps on records

#### 8. SETTINGS & PREFERENCES (Customer)
- [x] Language settings (English, Spanish, French, German, Chinese)
- [x] Theme settings (Light, Dark, Blue)
- [x] Notification preferences (Enable/Disable)
- [x] Save settings to database
- [x] Reset to default option
- [x] Settings persistence across login sessions

#### 9. USER INTERFACE
- [x] Consistent color scheme throughout
- [x] Professional fonts and sizing
- [x] Centered windows on screen
- [x] Responsive button layout
- [x] Data grids with scrollbars
- [x] Clear title headers on all forms
- [x] Proper spacing and padding
- [x] Input fields with labels
- [x] Dropdown/Combobox for selections
- [x] Error messages for invalid input
- [x] Success messages for operations
- [x] Confirmation dialogs for delete operations

#### 10. ERROR HANDLING
- [x] Empty field validation
- [x] Data type validation
- [x] Unique constraint checking
- [x] Date format validation
- [x] User-friendly error messages
- [x] Confirmation before deletion
- [x] Try-catch exception handling

---

## Testing Procedures

### TEST SCENARIO 1: Admin Login
**Steps:**
1. Run application (python main.py)
2. Select "Admin" radio button
3. Enter username: admin
4. Enter the password configured in your local `.env`
5. Click Login

**Expected Result:**
- Admin Menu window opens
- Window shows "Welcome, admin!"
- Two buttons visible: "Manage Packages" and "Manage Staff"
- Logout button available

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 2: Customer Login
**Steps:**
1. Select "Customer" radio button
2. Register a local test customer username
3. Enter that customer's password
4. Click Login

**Expected Result:**
- Customer Menu window opens
- Window shows "Welcome, amal!"
- Three buttons visible: "View Packages", "Manage Reservations", "Settings & Preferences"
- Logout button available

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 3: New Customer Registration
**Steps:**
1. From login screen, click "Register" button
2. Enter new username: testuser
3. Enter email: testuser@hotel.com
4. Enter a strong local test password
5. Confirm the same local test password
6. Click Register

**Expected Result:**
- Success message: "Registration successful!"
- Can login with the registered test account

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 4: Password Reset
**Steps:**
1. Click "Reset Password" button
2. Enter the configured administrator username and password
3. Enter the registered customer username and email
4. Enter a new customer password

**Expected Result:**
- Incorrect administrator credentials are rejected without changing the account
- With valid administrator credentials and matching customer details, a success message appears
- Can log in with the reset customer password

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 5: Add New Package (Admin)
**Steps:**
1. Login as admin
2. Click "Manage Packages"
3. Fill in fields:
   - Package ID: P011
   - Package Name: Test Package
   - Cost per Person: 2500
   - Description: Test Description
   - Complementary: Test Amenities
4. Click "Add Package"

**Expected Result:**
- Success message displayed
- New package appears in data grid
- All fields cleared for next entry

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 6: Edit Package (Admin)
**Steps:**
1. From Manage Packages window
2. Double-click on P011 (Test Package)
3. Change Cost to 3000
4. Click "Edit"

**Expected Result:**
- Success message: "Package updated successfully!"
- Cost updates to 3000 in grid
- Package data loads correctly

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 7: Delete Package (Admin)
**Steps:**
1. Double-click on P011 to load
2. Click "Delete"
3. Confirm deletion in popup

**Expected Result:**
- Success message: "Package deleted successfully!"
- Package removed from grid

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 8: Search Packages (Customer)
**Steps:**
1. Login as customer
2. Click "View Packages"
3. Type "Luxury" in search box

**Expected Result:**
- Only "Luxury Suite" package displays
- Other packages hidden
- Grid updates in real-time

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 9: Add Staff Member (Admin)
**Steps:**
1. Login as admin
2. Click "Manage Staff"
3. Fill in fields:
   - Staff ID: S020
   - Name: John Doe
   - Gender: Male
   - Department: Kitchen
   - Address: 123 Street
   - Contact: 1234567890
   - Email: john@hotel.com
4. Click "Add Staff"

**Expected Result:**
- Success message with salary: Rs.50000
- Salary auto-populated correctly for Kitchen department
- Staff appears in grid
- Salary is Rs.50000 (Kitchen rate)

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 10: Staff Department Salary Change (Admin)
**Steps:**
1. In Manage Staff form with existing staff
2. Clear Department field
3. Select different department: Maintenance

**Expected Result:**
- Salary field auto-updates to Rs.45000
- Change is immediate on selection

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 11: Search Staff by Name (Admin)
**Steps:**
1. In Manage Staff window
2. Type "John" in search box

**Expected Result:**
- Only staff with "John" in name display
- Real-time filtering works
- Click Clear shows all staff again

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 12: Create Reservation (Customer) - 10 Pax
**Steps:**
1. Login as customer
2. Click "Manage Reservations"
3. Fill in fields:
   - Reservation ID: C010
   - Full Name: John Customer
   - Email: john@example.com
   - Mobile: 1234567890
   - Reservation Date: 2026-07-15
   - Number of Pax: 10
4. Click "Create"

**Expected Result:**
- Total Cost auto-calculates: 10 × Rs.3000 = Rs.30000
- Success message displayed
- Reservation appears in grid
- Status shows "Pending"

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 13: Create Reservation (Customer) - 20 Pax
**Steps:**
1. In Manage Reservations
2. Create new reservation with Pax: 20

**Expected Result:**
- Total Cost calculates: 20 × Rs.2500 = Rs.50000
- Correct rate applied (≤ 25 range)

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 14: Create Reservation (Customer) - 40 Pax
**Steps:**
1. Create reservation with Pax: 40

**Expected Result:**
- Total Cost calculates: 40 × Rs.1500 = Rs.60000
- Correct rate applied (≤ 50 range)

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 15: Create Reservation (Customer) - 100 Pax
**Steps:**
1. Create reservation with Pax: 100

**Expected Result:**
- Total Cost calculates: 100 × Rs.1000 = Rs.100000
- Correct rate applied (> 50 range)

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 16: Edit Reservation (Customer)
**Steps:**
1. In Manage Reservations
2. Double-click on C010 reservation
3. Change Pax from 10 to 15
4. Verify cost updates to: 15 × Rs.3000 = Rs.45000
5. Click "Edit"

**Expected Result:**
- Cost updates immediately on pax change
- Success message: "Reservation updated successfully!"
- Reservation updated in grid

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 17: Download Reservation (Customer)
**Steps:**
1. In Manage Reservations
2. Double-click on C010 to load
3. Click "Download"
4. Choose save location
5. Confirm file created

**Expected Result:**
- File dialog opens
- File saved as: reservation_C010.csv
- File contains:
  - Header row with all column names
  - One data row with reservation info
  - Can open in Excel/text editor

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 18: Delete Reservation (Customer)
**Steps:**
1. Load a reservation (double-click)
2. Click "Delete"
3. Confirm deletion

**Expected Result:**
- Confirmation dialog appears
- Success message on deletion
- Reservation removed from grid

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 19: Save Settings (Customer)
**Steps:**
1. Login as customer
2. Click "Settings & Preferences"
3. Change Language to Spanish
4. Change Theme to Dark
5. Disable Notifications
6. Click "Save Settings"

**Expected Result:**
- Success message displayed
- Settings saved to database
- Close window and re-login
- Settings are restored (Language: Spanish, Theme: Dark, Notifications: Off)

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 20: Reset to Default Settings
**Steps:**
1. In Settings window
2. Click "Reset to Default"

**Expected Result:**
- Language resets to English
- Theme resets to Light
- Notifications checkbox becomes checked
- Message: "Settings reset to default. Click 'Save Settings' to apply."

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 21: Invalid Date Format
**Steps:**
1. In Manage Reservations
2. Enter reservation date: 07/15/2026 (wrong format)
3. Click "Create"

**Expected Result:**
- Error message: "Invalid date format! Use YYYY-MM-DD"
- Reservation not created

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 22: Empty Fields Validation
**Steps:**
1. In Manage Reservations
2. Leave some fields empty
3. Click "Create"

**Expected Result:**
- Error message: "Please fill all fields!"
- Reservation not created

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 23: Duplicate Reservation ID
**Steps:**
1. Create reservation with ID: C010
2. Try to create another with same ID: C010
3. Click "Create"

**Expected Result:**
- Error message: "Reservation ID already exists!"

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 24: Invalid Number of Pax
**Steps:**
1. In Manage Reservations
2. Enter Pax: abc (non-numeric)
3. Click "Create"

**Expected Result:**
- Error message: "Please enter valid number of pax!"

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

### TEST SCENARIO 25: Exit Application
**Steps:**
1. From login screen
2. Click "Exit" button
3. Confirm exit

**Expected Result:**
- Application closes gracefully
- No errors

**Status:** ☐ Tested ☐ Passed ☐ Failed

---

## Performance Testing

### TEST: Database Query Response Time
**Objective**: Verify queries complete within acceptable time

| Operation | Expected Time | Notes |
|-----------|---------------|-------|
| Load 100 Reservations | < 500ms | Should display instantly |
| Search Packages | < 200ms | Real-time search |
| Load Staff List | < 300ms | With 50+ staff |
| Save Settings | < 100ms | Database write |

### TEST: Memory Usage
- Application startup: < 50MB
- After loading 100 reservations: < 100MB
- No memory leaks after 1 hour use

---

## Compatibility Testing

### Operating Systems
- [ ] Windows 10/11
- [ ] macOS 10.14+
- [ ] Ubuntu 18.04+

### Python Versions
- Desktop application: Python 3.7 or later (validate on each supported platform)
- Optional Django 6 application: Python 3.12 or later

### Screen Resolutions
- [ ] 1024x768
- [ ] 1280x720
- [ ] 1920x1080
- [ ] 2560x1440

---

## Security Testing

### TEST: SQL Injection
**Input**: `' OR '1'='1`
**Expected**: Query fails safely (parameterized queries used)

### TEST: Admin Bypass
**Input**: Various invalid admin credentials
**Expected**: Login fails, no bypass possible

### TEST: Session Management
**Steps**:
1. Login as customer
2. Close application
3. Open application again
4. Check if still logged in

**Expected**: Fresh login required every time

---

## Database Integrity Testing

### TEST: Data Consistency
```sql
SELECT COUNT(*) FROM Reservations;  -- Should reflect created count
SELECT COUNT(*) FROM Staff;  -- Should reflect added count
SELECT COUNT(*) FROM Packages;  -- Should be 10 + added count
```

### TEST: Constraint Validation
- Unique ID constraints enforced
- Primary keys prevent duplicates
- Foreign key relationships (if implemented)

---

## Regression Testing Checklist

After any code change:
- [ ] Login still works (admin and customer)
- [ ] CRUD for all modules works
- [ ] Cost calculation accurate
- [ ] Settings persist
- [ ] No new error messages
- [ ] GUI renders correctly
- [ ] Database queries complete

---

## Issue Log Template

| Issue ID | Description | Severity | Status | Fix Date |
|----------|-------------|----------|--------|----------|
| BUG-001  | Example bug | High | Open | - |

---

**Total Features**: 35+ core features implemented
**Estimated Testing Time**: 4-6 hours
**Last Updated**: 2026-06-08
