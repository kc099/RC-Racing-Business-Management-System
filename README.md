# RC Racing Business Management System

A Django-based backend application for managing RC racing business operations with user authentication and wallet functionality.

## Features

- User Registration and Authentication (JWT-based)
- User Login/Logout
- User Profile Management
- Wallet System for each user
- Wallet Transactions (Add/Deduct funds)
- REST API endpoints
- SQLite Database (easily switchable to PostgreSQL)

## Tech Stack

- **Backend Framework**: Django 4.2.7
- **API Framework**: Django REST Framework 3.14.0
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: SQLite (default) / PostgreSQL ready
- **CORS**: django-cors-headers

## Project Structure

```
RC-Racing-Business-Management-System/
├── rc_racing_backend/         # Main project directory
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI configuration
├── users/                     # Users app
│   ├── models.py             # User and Wallet models
│   ├── views.py              # API views
│   ├── serializers.py        # DRF serializers
│   ├── urls.py               # App URL patterns
│   └── admin.py              # Admin configuration
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd RC-Racing-Business-Management-System
```

### 2. Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Create a superuser (optional, for admin access)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Authentication Endpoints

#### 1. User Registration
- **URL**: `/api/auth/register/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "securepass123",
    "password_confirm": "securepass123",
    "phone_number": "+1234567890"
}
```
- **Success Response** (201):
```json
{
    "user": {
        "id": 1,
        "username": "johndoe",
        "email": "john@example.com",
        "phone_number": "+1234567890",
        "created_at": "2024-01-01T00:00:00Z"
    },
    "tokens": {
        "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
        "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
    },
    "message": "User registered successfully"
}
```

#### 2. User Login
- **URL**: `/api/auth/login/`
- **Method**: `POST`
- **Auth Required**: No
- **Body**:
```json
{
    "username": "johndoe",
    "password": "securepass123"
}
```
- **Success Response** (200):
```json
{
    "user": {
        "id": 1,
        "username": "johndoe",
        "email": "john@example.com",
        "phone_number": "+1234567890",
        "created_at": "2024-01-01T00:00:00Z"
    },
    "tokens": {
        "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
        "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
    },
    "message": "Login successful"
}
```

#### 3. User Logout
- **URL**: `/api/auth/logout/`
- **Method**: `POST`
- **Auth Required**: Yes (Bearer Token)
- **Headers**: `Authorization: Bearer <access_token>`
- **Body**:
```json
{
    "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```
- **Success Response** (200):
```json
{
    "message": "Logout successful"
}
```

#### 4. Get/Update User Profile
- **URL**: `/api/auth/profile/`
- **Methods**: `GET`, `PUT`, `PATCH`
- **Auth Required**: Yes (Bearer Token)
- **Headers**: `Authorization: Bearer <access_token>`
- **GET Success Response** (200):
```json
{
    "id": 1,
    "username": "johndoe",
    "email": "john@example.com",
    "phone_number": "+1234567890",
    "created_at": "2024-01-01T00:00:00Z"
}
```

### Wallet Endpoints

#### 5. Get Wallet Details
- **URL**: `/api/wallet/`
- **Method**: `GET`
- **Auth Required**: Yes (Bearer Token)
- **Headers**: `Authorization: Bearer <access_token>`
- **Success Response** (200):
```json
{
    "id": 1,
    "user": {
        "id": 1,
        "username": "johndoe",
        "email": "john@example.com",
        "phone_number": "+1234567890",
        "created_at": "2024-01-01T00:00:00Z"
    },
    "balance": "100.00",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-01T00:00:00Z"
}
```

#### 6. Wallet Transaction (Add/Deduct Funds)
- **URL**: `/api/wallet/transaction/`
- **Method**: `POST`
- **Auth Required**: Yes (Bearer Token)
- **Headers**: `Authorization: Bearer <access_token>`
- **Body (Add Funds)**:
```json
{
    "amount": "50.00",
    "transaction_type": "add"
}
```
- **Body (Deduct Funds)**:
```json
{
    "amount": "25.00",
    "transaction_type": "deduct"
}
```
- **Success Response** (200):
```json
{
    "message": "Funds added successfully",
    "new_balance": "150.00"
}
```

## Authentication

This API uses JWT (JSON Web Tokens) for authentication. After registration or login, you'll receive:

1. **Access Token**: Short-lived token (1 hour) for API requests
2. **Refresh Token**: Long-lived token (7 days) to get new access tokens

### Using Authentication

Include the access token in the Authorization header for protected endpoints:

```
Authorization: Bearer <your_access_token>
```

### Token Refresh

When your access token expires, use the refresh token to get a new one:

```bash
curl -X POST http://localhost:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "<your_refresh_token>"}'
```

## Models

### User Model
- Extends Django's AbstractUser
- Fields: username, email, phone_number, created_at, updated_at
- Each user automatically gets a wallet upon registration

### Wallet Model
- One-to-One relationship with User
- Fields: balance, created_at, updated_at
- Methods: add_funds(), deduct_funds()

## Admin Panel

Access the Django admin panel at `http://localhost:8000/admin/`

Features:
- User management
- Wallet management
- View and edit all records

## Development

### Running Tests

```bash
python manage.py test
```

### Creating Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Code Style

This project follows PEP 8 guidelines for Python code.

## Security Notes

- The `SECRET_KEY` in settings.py should be changed in production
- `DEBUG = True` should be set to `False` in production
- `CORS_ALLOW_ALL_ORIGINS` should be configured with specific origins in production
- Use PostgreSQL or another production database instead of SQLite
- Set up proper environment variables for sensitive data

## Environment Variables (Production)

Create a `.env` file with:

```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=your-domain.com
DATABASE_URL=postgres://user:pass@localhost/dbname
CORS_ALLOWED_ORIGINS=https://your-frontend.com
```

## Future Enhancements

- Password reset functionality
- Email verification
- Transaction history
- Payment gateway integration
- Race event management
- Racer profiles
- Leaderboards

## Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue on GitHub.
