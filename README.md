# LIV Hotel: Desktop Hotel Management System

LIV Hotel is a role-based hotel management application developed using Python, Tkinter, and SQLite. It provides dedicated desktop workflows for administrators and customers, supporting hotel package management, staff administration, reservation handling, and automated billing. An optional Django web application is also included for browser-based access.

> **Note:** The primary application is a Python desktop application. An optional Django implementation is included in the `web/` directory.

---

## Features

### 🏨 Hotel & Package Management

- **Package Management:** Create, update, view, and delete hotel packages.
- **Package Catalog:** Browse and search available hotel packages.
- **Package Pricing:** Automatically calculate reservation costs based on package prices and guest counts.
- **Tier Administration:** Manage hotel package offerings and pricing.

### 📅 Reservation Management & Automated Billing

- **Reservation Management:** Create, view, update, and cancel reservations.
- **Automated Billing:** Calculate total reservation costs based on the selected package and number of guests.
- **Reservation Tracking:** Manage reservation statuses through the administrator interface.
- **Customer Reservations:** Allow customers to manage their own bookings.
- **CSV Export:** Export reservation information for record-keeping.

### 👥 Staff & Customer Management

- **Staff Administration:** Manage staff records and automatically calculated department salaries.
- **Customer Registration:** Allow customers to create accounts and securely sign in.
- **Profile Preferences:** Save language, theme, and notification preferences.
- **Password Reset:** Require administrator credentials and matching customer account details before resetting a password.

### 🔐 Authentication & Security

- **Role-Based Access:** Separate administrator and customer workflows.
- **Password Protection:** PBKDF2-HMAC-SHA256 password hashing and an 8-character minimum for new or reset desktop customer passwords.
- **Secure Administrator Configuration:** Load administrator credentials through environment variables.
- **Reservation Ownership:** Enforce customer reservation access through backend database queries.
- **System-Generated IDs:** Automatically generate customer, staff, package, and reservation identifiers.

---

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Desktop Application** | Python, Tkinter |
| **Database** | SQLite |
| **Optional Web Application** | Django |
| **Password Security** | PBKDF2-HMAC-SHA256 |
| **Configuration Management** | Environment Variables |
| **Data Export** | CSV |

---

## Getting Started

### Prerequisites

For the desktop application, install:

- Python 3.7 or later
- Tkinter (required for the desktop interface)

**Linux users:** Install Tkinter if it is not already available:

```bash
sudo apt install python3-tk
```

The optional Django 6 web application requires Python 3.12 or later and the dependencies in `requirements.txt`.

---

## Quick Start: Desktop Application

### 1. Configure Environment Variables

Create a local `.env` file using the provided `.env.example` template.

**Windows:**

```powershell
copy .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Configure your administrator credentials in `.env`:

```env
LIV_HOTEL_ADMIN_USERNAME=your_admin_username
LIV_HOTEL_ADMIN_PASSWORD=your_strong_unique_password
```

> **Security Note:** Never commit your actual `.env` file or administrator credentials to GitHub. There are no published default administrator credentials.

### 2. Start the Application

Run the desktop application:

```bash
python main.py
```

The local SQLite database is initialized automatically on the first startup.

Alternatively, use the provided startup scripts:

- **Windows:** `run.bat`
- **macOS / Linux:** `bash run.sh`

### 3. Sign In

- **Administrator:** Select Admin and use the credentials configured in `.env`.
- **Customer:** Select Customer and sign in using an account created through registration.
- **Password reset:** An administrator must perform the reset and verify the customer account details. Email address knowledge alone does not authorize a reset.

---

## Main Application Workflows

### Administrator

Administrators can:

- Manage hotel packages and pricing.
- Manage staff records and department salaries.
- View, create, update, delete, and cancel reservations.
- Update reservation statuses.
- Oversee hotel management operations.

### Customer

Customers can:

- Register and sign in to their accounts.
- Browse and search available hotel packages.
- Create, update, and cancel their own reservations.
- Export their reservation records.
- Manage language, theme, and notification preferences.

Customer reservation access is enforced through backend database queries to prevent access to other customers' bookings.

### Reservation Pricing & Automated Billing

The application calculates reservation costs automatically.

**Booking process:**

1. Select an available hotel package.
2. Enter the number of guests.
3. The application calculates the total reservation amount.

**Billing formula:**

```text
Total Amount = Package Cost Per Person × Number of Guests
```

The selected package and its booking-time price are saved with the reservation.

---

## Optional Django Web Application

The `web/` directory contains an optional Django implementation for browser-based access.

### Installation & Setup

Use Python 3.12 or later for the optional web application. Install its dependencies:

```bash
pip install -r requirements.txt
```

Apply database migrations:

```bash
python web/manage.py migrate
```

The settings load the root `.env` file when present. For local development, enable Django debug mode for the current shell, then start the server:

**Windows PowerShell:**
```powershell
$env:DJANGO_DEBUG = "True"
python web/manage.py runserver
```

**macOS / Linux:**
```bash
export DJANGO_DEBUG=True
python web/manage.py runserver
```

The Django settings load the root `.env` file when present. For production, set a persistent `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False`, and `DJANGO_ALLOWED_HOSTS` to the deployment hostnames. HTTPS redirects, secure session/CSRF cookies, and HSTS are enabled by default when debug mode is off; serve the app only behind correctly configured HTTPS.

For Django administration, create an administrator using Django's `createsuperuser` command.

### Django Reservation Security

The Django implementation includes:

- Customer access restricted to their own reservations.
- Authorized staff access for reservation management.
- POST-only reservation cancellation.
- CSRF protection for cancellation requests.

---

## Project Structure

```text
LIV-Hotel/
│
├── main.py                         # Desktop login and registration
├── admin_menu.py                   # Administrator dashboard
├── customer_menu.py                # Customer dashboard
├── manage_packages.py              # Hotel package management
├── manage_staff.py                 # Staff management
├── manage_reservations.py          # Reservation management
├── view_packages.py                # Customer package browser
├── settings.py                     # Customer preferences
│
├── db_init.py                      # SQLite initialization and migrations
├── db_operations.py                # Database and authentication operations
├── app_config.py                   # Environment configuration loader
│
├── web/                            # Optional Django application
│
├── .env.example                    # Safe configuration template
├── requirements.txt                # Python dependencies
├── run.bat                         # Windows startup script
├── run.sh                          # macOS/Linux startup script
└── README.md
```

---

## Security & Privacy

- Local environment files, SQLite databases, caches, logs, backups, exports, uploads, media files, and screenshots are excluded through `.gitignore`.
- The database is stored in the user's application-data directory with restrictive permissions where supported. Existing project-local `HotelDB.db` files are copied on first launch and left intact as a backup.
- Customer passwords are stored using PBKDF2 password hashing.
- Administrator credentials are configured through environment variables rather than hardcoded in source code.
- Customer reservation ownership is enforced through backend database operations.
- Real customer, staff, reservation, and export data should never be included in the public repository.

Before publishing changes, review the Git staging list:

```bash
git add --dry-run .
```

---

## Verification

Run the Django system checks:

```bash
python web/manage.py check
```

Check for pending migrations:

```bash
python web/manage.py makemigrations --check --dry-run
```

Run the reservation authorization tests:

```bash
python web/manage.py test hotel.tests.test_reservation_authorization -v 2
```

---

## Troubleshooting

| Issue | Resolution |
|---|---|
| Admin login is unavailable | Confirm that `.env` exists in the project root and contains both administrator variables. Restart the application after changes. |
| Tkinter is unavailable | Install the platform-specific Tkinter package and restart Python. |
| Database errors | Ensure the user application-data directory is writable. The SQLite database is initialized automatically. |
| Django migration errors | Run `python web/manage.py migrate` from the project root. |

---

## License & Disclaimer

This repository is published for **portfolio and educational purposes**.

No license is currently granted for redistribution, modification, or commercial use. All rights are reserved by the author.

---

## Author

**LIVINGSAN**