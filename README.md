# LIV Hotel Management System

A comprehensive hotel management system developed using Python and SQLite. This application includes role-based access control with separate interfaces for administrators and customers.

## Features

### 1. **Login System**
- Role-based login (Admin/Customer)
- User registration for new customers
- Password reset functionality
- Admin credentials are configured locally through `.env` and are never committed.
- Create customer accounts locally through the Register screen.

### 2. **Admin Dashboard**
Administrators have access to:

#### Manage Packages
- Add new packages with pricing and descriptions
- Edit existing packages
- Delete packages
- Auto-generated 10 sample packages included

#### Manage Staff
- Add staff members with auto-calculated salaries based on department
- Edit staff details
- Delete staff records
- Search by staff name
- Departments: Maintenance, Kitchen, Housekeeping, Banquets
- Salary rates:
  - Maintenance: Rs. 45,000
  - Kitchen: Rs. 50,000
  - Housekeeping: Rs. 30,000
  - Banquets: Rs. 60,000

### 3. **Customer Dashboard**
Customers have access to:

#### View Packages
- Browse all available packages
- Search packages by name
- View package details including description and complementary services

#### Manage Reservations
- Create new reservations
- Edit existing reservations
- Cancel reservations
- Download reservation details as CSV
- Dynamic cost calculation based on number of pax:
  - ≤ 15 pax: Rs. 3,000 per person
  - ≤ 25 pax: Rs. 2,500 per person
  - ≤ 50 pax: Rs. 1,500 per person
  - > 50 pax: Rs. 1,000 per person

#### Settings & Preferences
- Language settings
- Theme customization
- Notification preferences

## Database Structure

### Tables Created

**Login** - Customer credentials
- id, username, password, email, created_date

**Packages** - Available packages
- id, name, cost_per_person, description, complementary

**Reservations** - Customer reservations
- id, full_name, email, mobile, reservation_date, no_of_pax, total_cost, status, created_date

**Staff** - Staff member information
- id, name, photo, gender, department, address, contact_number, email, salary, grama_certificate, police_report, created_date

**UserSettings** - User preferences
- id, username, language, theme, notifications

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Steps

1. **Navigate to project directory:**
```bash
cd "c:\Users\USER\Desktop\XYZ hotel"
```

2. **Install required packages:**
```bash
pip install -r requirements.txt
```

3. **Run the application:**
```bash
python main.py
```

## Usage

### Starting the Application
```bash
python main.py
```

The login window will appear. Select your account type (Admin or Customer) and enter credentials.

### Admin Workflow
1. Login with admin credentials
2. Click "Manage Packages" or "Manage Staff"
3. Add/Edit/Delete records as needed
4. Click Logout to return to login screen

### Customer Workflow
1. Register a new account or login with existing credentials
2. Browse packages and manage reservations
3. Download reservation confirmation as CSV
4. Customize settings and preferences
5. Click Logout to return to login screen

## Files Structure

```
XYZ hotel/
├── main.py                    # Main application entry point (Login Form)
├── admin_menu.py             # Admin main menu
├── customer_menu.py          # Customer main menu
├── db_init.py                # Database initialization script
├── db_operations.py          # Database operations module
├── manage_reservations.py    # Reservation management form
├── manage_packages.py        # Package management form (Admin)
├── manage_staff.py           # Staff management form (Admin)
├── view_packages.py          # Package viewing form (Customer)
├── settings.py               # Settings and preferences form
├── requirements.txt          # Python dependencies
├── README.md                 # This file
└── HotelDB.db               # SQLite database (auto-created)
```

## Local Configuration

Copy `.env.example` to `.env`, set strong administrator credentials, and do not commit `.env` or `HotelDB.db`.

## Features in Detail

### Reservation Cost Calculation
The system automatically calculates reservation costs based on the number of pax:
- The rates mentioned above are applied
- Total cost is calculated automatically when number of pax is entered
- Cost information is displayed in the form before submission

### Download Reservation
- Customers can download their reservation as a CSV file
- The file contains all reservation details including ID, guest name, contact info, and cost

### Staff Salary Auto-generation
- When selecting a department, the salary is automatically populated
- Salary cannot be manually changed; it's based on department

### Settings Persistence
- User preferences (language, theme) are saved to the database
- Settings are restored when the user logs in again

## Troubleshooting

### Database Not Found
If you get a database error, the system will automatically create the database on first run.

### Port Already in Use
The application doesn't use network ports, so this shouldn't be an issue.

### Import Errors
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### GUI Not Displaying
Ensure Tkinter is available. On Linux, install with:
```bash
sudo apt-get install python3-tk
```

## Future Enhancements

Potential features for future versions:
- Preview/download tools for saved staff verification attachments
- Email notifications for reservations
- Advanced reporting and analytics
- Room management module
- Billing and payment processing
- Multi-language support implementation
- Mobile application

## Technical Stack

- **Language**: Python 3.7+
- **GUI Framework**: Tkinter (built-in)
- **Database**: SQLite 3
- **Data Format**: CSV (for reservation downloads)

## License

This project is developed for LIV Hotel Management System.

## Support

For issues or questions, please contact the development team.

---

**Version**: 1.0.0  
**Last Updated**: 2026-06-08  
**Developer**: Software Development Team
