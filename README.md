# TeeDin

A Django-based web application with custom user authentication system, featuring email-based login, user registration, and session management.

## Features

- **Custom User Authentication**: Email-based user authentication system instead of the default Django username
- **User Registration**: New users can register with email and password
- **Login System**: Secure login with optional "Remember Me" functionality (30-day session)
- **Session Management**: Automatic session expiry when browser closes (or 30 days if "Remember Me" is checked)
- **User Profile**: Support for storing user's full name and phone number
- **Auto-reload**: Development server with browser auto-reload on code changes

## Tech Stack

- **Framework**: Django 5.2.12
- **Database**: SQLite (default)
- **Python**: 3.10+
- **Additional Tools**: django-browser-reload for development

## Project Structure

```
teedin/
├── main.py                 # Project entry point
├── pyproject.toml         # Project configuration and dependencies
├── README.md              # Documentation
├── db.sqlite3             # SQLite database
├── manage.py              # Django management script
├── teedin/                # Main Django project settings
│   ├── settings.py        # Django settings
│   ├── urls.py           # Main URL configuration
│   ├── asgi.py           # ASGI configuration
│   └── wsgi.py           # WSGI configuration
└── myapp/                 # Main application
    ├── models.py         # Custom user model
    ├── views.py          # Views for home, login, register
    ├── urls.py           # App URL routing
    ├── forms.py          # User forms (login, register)
    ├── admin.py          # Admin panel configuration
    ├── templates/        # HTML templates
    │   ├── homepage.html
    │   ├── login.html
    │   └── register.html
    └── migrations/       # Database migrations
```

## Installation

### Prerequisites
- Python 3.10 or higher
- pip or uv package manager

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone https://github.com/Pudcharapx/TeeDin.git
   cd TeeDin
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -e .
   # or if using uv:
   uv pip install -e .
   ```

4. **Apply migrations**
   ```bash
   cd teedin
   python manage.py migrate
   cd ..
   ```

5. **Create a superuser (admin account)**
   ```bash
   cd teedin
   python manage.py createsuperuser
   cd ..
   ```

6. **Run the development server**
   ```bash
   cd teedin
   uv run manage.py runserver
   # or
   python manage.py runserver
   ```

   The application will be available at `http://127.0.0.1:8000/`

## Usage

### User Registration
- Navigate to `/register/` to create a new user account
- Enter email, password, and confirm password
- User profile fields (full name, phone number) are optional

### User Login
- Navigate to `/login/` to sign in
- Use your registered email and password
- Check "Remember Me" to stay signed in for 30 days
- Without "Remember Me", session ends when browser closes

### Admin Panel
- Access admin panel at `/admin/`
- Log in with your superuser credentials
- Manage users and view custom user information

## Custom User Model

The project uses a custom user model (`CustomUser`) with the following fields:
- **email**: Unique email address (used for login)
- **password**: Hashed password
- **full_name**: Optional full name
- **phone_number**: Optional phone number
- **is_active**: Account activation status
- **is_staff**: Staff status for admin access
- **date_joined**: Account creation timestamp

## Developer Notes

- This project uses Django's custom user model extending `AbstractBaseUser`
- All user authentication is based on email instead of username
- The "Remember Me" feature sets session expiry to 2,592,000 seconds (30 days)
- Browser auto-reload is enabled for faster development with `django-browser-reload`

## Future Enhancements

- Email verification for new registrations
- Password reset functionality
- User profile management page
- Two-factor authentication
- Social login integration

## License

This project is open source and available under the MIT License.

## Author

Created with ❤️ by Pudcharapx
