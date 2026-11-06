# LIV Hotel Management System - Quick Start Guide

## Getting Started

### Option 1: Windows Users
Simply double-click `run.bat` in the project folder. The application will automatically initialize the database (if needed) and launch.

### Option 2: Mac/Linux Users
Open terminal and run:
```bash
bash run.sh
```

### Option 3: Manual Start
```bash
cd "path/to/XYZ hotel"
python main.py
```
The desktop application supports Python 3.7 or later and uses the standard-library Tkinter and SQLite modules. The optional Django web application requires Python 3.12 or later and the dependency in `requirements.txt`.

## Login & Access

### Admin Access
Copy `.env.example` to `.env` and configure `LIV_HOTEL_ADMIN_USERNAME` and `LIV_HOTEL_ADMIN_PASSWORD` with local values.

**After Login - Admin Menu Shows:**
- Manage Packages
- Manage Staff
- Logout

### Customer Access
Create a customer account by clicking "Register" on the login screen.

**After Login - Customer Menu Shows:**
- View Packages
- Manage Reservations
- Settings & Preferences
- Logout

## Step-by-Step Workflows

### WORKFLOW 1: Admin - Adding a New Package

1. Login using the administrator credentials configured in your local `.env`
2. Click **Manage Packages**
3. Fill in the following fields:
   - **Package ID**: Unique identifier (e.g., P011)
   - **Package Name**: Name of the package (e.g., "Summer Special")
   - **Cost per Person (Rs.)**: Price per guest (e.g., 2500)
   - **Description**: Package details
   - **Complementary**: Included amenities
4. Click **Add Package**
5. See success message and new package appears in the list
6. Click **Close** to return to admin menu

### WORKFLOW 2: Admin - Managing Staff

1. Login as Admin
2. Click **Manage Staff**
3. To **Add Staff**:
   - Enter Staff ID (e.g., S001)
   - Enter Full Name
   - Select Gender from dropdown
   - Select Department (salary auto-fills):
     - Maintenance → Rs. 45,000
     - Kitchen → Rs. 50,000
     - Housekeeping → Rs. 30,000
     - Banquets → Rs. 60,000
   - Enter Address, Contact Number, Email
   - Click **Add Staff**

4. To **Edit Staff**:
   - Double-click on staff member in list
   - Modify details
   - Click **Update**

5. To **Delete Staff**:
   - Double-click to select
   - Click **Delete** and confirm

6. To **Search Staff**:
   - Type name in search box
   - Results auto-filter as you type

### WORKFLOW 3: Customer - Making a Reservation

1. Login as Customer
2. Click **Manage Reservations**
3. Fill in reservation details:
   - **Reservation ID**: Unique ID (e.g., C001)
   - **Full Name**: Guest name
   - **Email Address**: Contact email
   - **Mobile**: Phone number
   - **Reservation Date**: Format YYYY-MM-DD (e.g., 2026-07-15)
   - **Number of Pax**: Enter number (total cost auto-calculates!)
   
   **Cost Calculation Example:**
   - 10 pax → 10 × Rs.3,000 = Rs.30,000
   - 20 pax → 20 × Rs.2,500 = Rs.50,000
   - 30 pax → 30 × Rs.1,500 = Rs.45,000
   - 60 pax → 60 × Rs.1,000 = Rs.60,000

4. Click **Create** to save reservation
5. Reservation appears in the list below

### WORKFLOW 4: Customer - Modifying a Reservation

1. Click on a reservation in the list (double-click)
2. Details load into the form
3. Modify any field (cost auto-updates if you change pax)
4. Click **Edit** to save changes

### WORKFLOW 5: Customer - Downloading Reservation

1. Click on reservation in list (to load it into form)
2. Click **Download**
3. Choose save location on your computer
4. File saves as `reservation_[ID].csv`

**Downloaded File Contains:**
- Reservation ID
- Guest Full Name
- Email Address
- Mobile Number
- Reservation Date
- Number of Pax
- Total Cost
- Status
- Creation Date/Time

### WORKFLOW 6: Customer - Viewing Packages

1. Login as Customer
2. Click **View Packages**
3. Browse all available packages in the table
4. To **Search Package**:
   - Type package name in search box
   - Results auto-filter as you type
5. Press **Clear** to see all packages again

### WORKFLOW 7: Customer - Customizing Settings

1. Login as Customer
2. Click **Settings & Preferences**
3. Options available:
   - **Language**: Choose from English, Spanish, French, German, Chinese
   - **Theme**: Select Light, Dark, or Blue theme
   - **Notifications**: Enable/Disable notifications
4. Click **Save Settings** to store preferences
5. Your settings will be remembered next time you login

### WORKFLOW 8: Admin - Editing a Package

1. Login as Admin
2. Click **Manage Packages**
3. Double-click on package in list
4. Details load into the form
5. Modify any field
6. Click **Edit** to save changes

## Important Notes

### Reservation ID Format
- Typically use C001, C002, C003, etc. for customers
- Must be unique (can't have duplicates)

### Date Format
- Always use YYYY-MM-DD format
- Example: 2026-12-25 (not 12/25/2026)

### Number of Pax
- Must be a positive whole number
- Total cost auto-calculates based on the rates table

### Database
- Stored in the current user's application-data directory
- Automatically created on first run
- Contains all packages, reservations, staff, and settings
- Existing project-folder `HotelDB.db` files are copied on first launch and left intact as a backup

## Common Issues & Solutions

### Issue: "Please enter valid number of pax!"
**Solution**: Make sure you enter a whole number (no decimals or letters) in the pax field.

### Issue: "Invalid date format! Use YYYY-MM-DD"
**Solution**: Enter dates in YYYY-MM-DD format (e.g., 2026-06-15)

### Issue: "Reservation ID already exists!"
**Solution**: Use a unique ID. Try C002, C003, etc.

### Issue: "Username already exists!"
**Solution**: During registration, choose a unique username that hasn't been used before.

### Issue: Application won't start
**Solution**: 
1. Ensure Python 3.7+ is installed for the desktop app
2. Install Tkinter if it is not included with your Python installation
3. Check if all files are in the same folder

The optional Django web app requires Python 3.12+; install its dependency with `pip install -r requirements.txt`.

## Default Sample Data

### Pre-loaded Packages (10 Total)
- P001: Luxury Suite (Rs.5,000/person)
- P002: Business Package (Rs.3,500/person)
- P003: Family Bundle (Rs.2,500/person)
- P004: Weekend Getaway (Rs.3,000/person)
- P005: Honeymoon Suite (Rs.6,000/person)
- P006: Corporate Event (Rs.2,000/person)
- P007: Adventure Package (Rs.4,000/person)
- P008: Budget Stay (Rs.1,500/person)
- P009: Festival Package (Rs.3,500/person)
- P010: Annual Retreat (Rs.4,500/person)

### Customer Accounts
Create local customer accounts through the registration screen. Customer data is stored only in the ignored local database.

## Advanced Features

### Multi-User Support
- Multiple customers can create accounts simultaneously
- Each customer has independent reservations
- Settings are per-user basis

### Dynamic Cost Calculation
The system intelligently calculates costs:
```
No of Pax      Rate per Person
≤ 15          Rs. 3,000
> 15 to ≤ 25  Rs. 2,500
> 25 to ≤ 50  Rs. 1,500
> 50          Rs. 1,000
```

### Staff Salary Auto-Generation
Salary is automatically assigned based on department:
- **Maintenance**: Rs. 45,000
- **Kitchen**: Rs. 50,000  
- **Housekeeping**: Rs. 30,000
- **Banquets**: Rs. 60,000

## Best Practices

1. **Use Consistent ID Formats**
   - Packages: P001, P002, etc.
   - Customers: C001, C002, etc.
   - Staff: S001, S002, etc.

2. **Regular Backups**
   - Back up the database from the current user's application-data directory
   - Backup before major updates

3. **Password Security**
   - Store administrator credentials only in the local `.env` file
   - Use unique, strong administrator and customer passwords

4. **Data Entry**
   - Double-check reservation dates
   - Verify guest contact information
   - Confirm pax count before creating reservation

## Support & Troubleshooting

For detailed technical information, see README.md

For feature requests or bug reports, contact the development team.

---

**Version**: 1.0.0  
**Last Updated**: 2026-06-08
