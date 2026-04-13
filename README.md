# User Management Application

A desktop application built with Python and Tkinter for managing user accounts. Features user registration, login authentication, and an admin panel for managing users.

## Features

- User registration and login with secure password hashing (bcrypt)
- Admin panel for managing users (activate, deactivate, change roles)
- User search functionality
- Paginated user list
- Remember me option

## Tech Stack

- **Language:** Python
- **GUI:** Tkinter
- **Database:** SQLite3
- **Password Hashing:** bcrypt

## Project Structure

```
├── PresentationLayer/       # UI frames (login, register, home, user management)
├── BusinessLagicLayer/      # Business logic and validation
├── DataAccessLayer/         # Database operations
├── CommonLayer/             # Shared entities, models, and utilities
├── main.py                  # Application entry point
└── setup_database.py        # Database initialization script
```

## Getting Started

### Prerequisites

- Python 3.9+

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/fariimani65-coder/UserManagementApplication.git
   cd UserManagementApplication
   ```

2. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

3. Set up the database
   ```bash
   python setup_database.py
   ```

4. Run the application
   ```bash
   python main.py
   ```

### Default Admin Account

- **Username:** admin
- **Password:** admin123

> Change the default admin password after your first login.
