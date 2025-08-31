# Healthcare Backend System

A Django REST Framework-based backend system for managing healthcare records with JWT authentication.

##  Project Link

[View the project on GitHub](https://github.com/ManishKumarCs/Healthcare-Backend)

## Features

- JWT-based authentication system
- Patient management (CRUD operations)
- Doctor management (CRUD operations)
- Patient-doctor mapping system
- PostgreSQL database integration
- Secure API endpoints with proper permissions

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Database Setup

Make sure PostgreSQL is installed and running. Create a database named `healthcare_db`:

```sql
CREATE DATABASE healthcare_db;
```

### 3. Environment Configuration

Update the `.env` file with your database credentials:

```
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_NAME=healthcare_db
DATABASE_USER=postgres
DATABASE_PASSWORD=your-password
DATABASE_HOST=localhost
DATABASE_PORT=5432
```

### 4. Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Superuser

```bash
python manage.py createsuperuser
```

### 6. Run the Server

```bash
python manage.py runserver
```

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register a new user
- `POST /api/auth/login/` - Login and get JWT tokens

### Patients
- `POST /api/patients/` - Create a new patient
- `GET /api/patients/` - List all patients (user's own)
- `GET /api/patients/<id>/` - Get patient details
- `PUT /api/patients/<id>/` - Update patient
- `DELETE /api/patients/<id>/` - Delete patient

### Doctors
- `POST /api/doctors/` - Create a new doctor
- `GET /api/doctors/` - List all doctors
- `GET /api/doctors/<id>/` - Get doctor details
- `PUT /api/doctors/<id>/` - Update doctor
- `DELETE /api/doctors/<id>/` - Delete doctor

### Mappings
- `POST /api/mappings/` - Assign doctor to patient
- `GET /api/mappings/` - List all mappings
- `GET /api/mappings/patient/<patient_id>/` - Get doctors for specific patient
- `DELETE /api/mappings/<id>/` - Remove doctor assignment

## Authentication

Include the JWT token in the Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Project Structure

```
healthcare_backend/
├── accounts/          # User authentication
├── patients/          # Patient management
├── doctors/           # Doctor management
├── mappings/          # Patient-doctor relationships
└── healthcare_backend/ # Main project settings
```
