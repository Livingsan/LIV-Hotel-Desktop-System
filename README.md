# LIV Hotel: Desktop Hotel Management System

LIV Hotel is a role-based hotel management application developed using Python, Tkinter, and SQLite. It provides dedicated workflows for administrators and customers, supporting hotel package management, staff administration, reservation handling, and automated billing.

An optional Django web application is also included for browser-based access.

> **Note:** The primary application is a Python desktop application. The optional Django implementation is available in the `web/` directory.

---

## Preview

<p align="center">
  <img src="docs/images/dashboard.png" alt="LIV Hotel Dashboard" width="600">
</p>

---

## Features

### 🏨 Hotel & Package Management
- **Package Management:** Create, update, view, and delete hotel packages.
- **Package Catalog:** Browse and search available hotel packages.
- **Package Pricing:** Automatically calculate reservation costs based on package prices and guest counts.
- **Tier Administration:** Manage hotel package offerings and pricing.

### 📅 Reservation Management & Automated Billing
- **Reservation Management:** Create, view, update, and cancel reservations.
- **Automated Billing:** Calculate reservation costs based on the selected package and number of guests.
- **Reservation Tracking:** Manage reservation statuses through the administrator interface.
- **Customer Reservations:** Allow customers to manage their own bookings.
- **CSV Export:** Export reservation information for record-keeping.

### 👥 Staff & Customer Management
- **Staff Administration:** Manage staff records and automatically calculated department salaries.
- **Customer Registration:** Allow customers to create accounts and securely sign in.
- **Profile Preferences:** Save language, theme, and notification preferences.
- **Password Reset:** Require administrator authorization and matching customer account details before resetting a password.

### 🔐 Authentication & Security
- **Role-Based Access:** Separate administrator and customer workflows.
- **Password Protection:** PBKDF2-HMAC-SHA256 password hashing for desktop customer accounts, with an 8-character minimum for new or reset passwords.
- **Secure Administrator Configuration:** Load administrator credentials through environment variables.
- **Reservation Ownership:** Scope desktop customer queries to the signed-in username and enforce ownership server-side in the Django app.
- **System-Generated IDs:** Automatically generate customer, staff, package, and reservation identifiers.

---

## Screenshots

### Dashboard
<p align="center">
  <img src="docs/images/dashboard.png" alt="LIV Hotel Dashboard" width="550">
</p>

### Reservation Management & Automated Billing
<p align="center">
  <img src="docs/images/reservation-management.png" alt="Reservation Management &amp; Automated Billing" width="750">
</p>

### Hotel Package Catalog & Tier Administration
<p align="center">
  <img src="docs/images/package-catalog.png" alt="Hotel Package Catalog &amp; Tier Administration" width="750">
</p>

### Staff Directory & Human Resource
<p align="center">
  <img src="docs/images/staff-management.png" alt="Staff Directory &amp; Human Resource" width="750">
</p>

---

## Tech Stack

| Layer | Technology |
|---|---|
| **Desktop Application** | Python, Tkinter |
| **Database** | SQLite |
| **Optional Web Application** | Django |
| **Optional Web Dependencies** | Django 6.0.10, Pillow |
| **Password Security** | PBKDF2-HMAC-SHA256 |
| **Configuration Management** | Environment Variables |
| **Data Export** | CSV |

---

## Getting Started

### Prerequisites

For the desktop application:

- Python 3.7 or later
- Tkinter
- pip

**Linux users:** Install Tkinter if it is not already available:

```bash
sudo apt install python3-tk
```

**Optional Django application:** Python 3.12 or later is required for the included Django 6 dependencies.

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
- **Password Reset:** An administrator must perform the reset and verify the customer account details. Email address knowledge alone does not authorize a reset.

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

The normal desktop customer workflow scopes reservation queries to the signed-in username. The local desktop application is intended for trusted local use; GUI roles are not a security boundary against someone with access to the same OS account and database. The optional Django app enforces reservation ownership on the server.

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

Use Python 3.12 or later and install the optional web dependencies:

```bash
python -m pip install -r requirements.txt
```

For local development, set `DJANGO_DEBUG=True` in the shell before running Django management commands.

**Windows PowerShell:**

```powershell
$env:DJANGO_DEBUG = "True"
python web/manage.py migrate
```

**macOS / Linux:**

```bash
export DJANGO_DEBUG=True
python web/manage.py migrate
```

Start the development server from the project root:

```bash
python web/manage.py runserver
```

For production, configure:

- `DJANGO_SECRET_KEY` with a secure, persistent secret.
- `DJANGO_DEBUG=False`.
- `DJANGO_ALLOWED_HOSTS` with the deployment hostnames.

HTTPS redirects, secure session/CSRF cookies, and HSTS are enabled by default when debug mode is disabled. Serve the application only behind correctly configured HTTPS.

For Django administration, create an administrator using:

```bash
python web/manage.py createsuperuser
```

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
├── main.py
├── admin_menu.py
├── customer_menu.py
├── manage_packages.py
├── manage_staff.py
├── manage_reservations.py
├── view_packages.py
├── settings.py
│
├── db_init.py
├── db_operations.py
├── app_config.py
│
├── web/
│   ├── config/
│   └── hotel/
│       ├── templates/
│       ├── tests/
│       └── migrations/
│
├── docs/
│   └── images/                     # Sanitized screenshots included in this README
│
├── screenshots/                    # Original local captures; ignored by Git
│
├── .env.example
├── requirements.txt
├── run.bat
├── run.sh
└── README.md
```

---

## Security & Privacy

- Local environment files, SQLite databases, caches, logs, backups, exports, uploads, and media files are excluded through `.gitignore`.
- The database is stored in the current user's application-data directory. POSIX systems receive restrictive directory and file modes; on Windows, access relies on the user profile's Windows ACLs. Existing project-local `HotelDB.db` files are copied on first launch and left intact as a backup.
- Customer passwords are stored using PBKDF2 password hashing.
- Administrator credentials are configured through environment variables rather than hardcoded in source code.
- Normal desktop customer reservation queries are scoped to the signed-in username; Django customer ownership is enforced server-side.
- Real customer, staff, reservation, and export data should never be included in the public repository.
- The screenshots shown above are sanitized copies in `docs/images/`; original captures under `screenshots/` are excluded from Git.
- The desktop application is intended for trusted local use. GUI roles do not protect data from someone with access to the same OS account and local database.

Before publishing changes, review the Git staging list:

```bash
git add --dry-run .
```

---

## Verification

Run the Django checks and tests from the project root. For local checks, enable Django debug mode in the current shell:

**Windows PowerShell:**

```powershell
$env:DJANGO_DEBUG = "True"
python web/manage.py check
python web/manage.py makemigrations --check --dry-run
python web/manage.py test hotel -v 2
```

**macOS / Linux:**

```bash
export DJANGO_DEBUG=True
python web/manage.py check
python web/manage.py makemigrations --check --dry-run
python web/manage.py test hotel -v 2
```

The Django tests live in the optional `web/hotel` app, so specify the `hotel` label; bare root-level Django test discovery does not find them.

Run the desktop security regression tests:

```bash
python -m unittest discover -s tests -v
```

---

## Troubleshooting

| Issue | Resolution |
|---|---|
| Admin login fails | Verify both administrator variables in the root `.env` file and restart the application. |
| Tkinter is unavailable | Install the Tkinter package for your operating system. |
| SQLite database errors | Ensure the application-data directory is writable. |
| Django migration errors | Run `python web/manage.py migrate` from the project root. |

---

## License & Disclaimer

This repository is published for **portfolio and educational purposes**.

No license is currently granted for redistribution, modification, or commercial use. All rights are reserved by the author.

---

## Author

**LIVINGSAN**