# HRMS Lite – Full Stack Application

## Project Overview
HRMS Lite is a lightweight web-based Human Resource Management System designed for internal administrative use.
The application allows an admin to manage employee records and track daily attendance.
The project focuses on clean architecture, stable functionality, and production readiness.

This project was developed as part of a full-stack coding assignment.

---

## Features

### Employee Management
- Add new employees
- View all employees
- Delete employees
- Validation for required fields and duplicate employee IDs
- Email format validation

### Attendance Management
- Mark daily attendance (Present / Absent)
- View attendance records per employee

---

## Tech Stack Used

### Backend
- Python
- FastAPI
- SQLAlchemy ORM

### Frontend
- HTML
- CSS
- Jinja2 Templates

### Database
- PostgreSQL

### Deployment
- Backend + Frontend: Render
- Database: PostgreSQL (Render)

### Create & Activate Virtual Environment
- python -m venv venv
- venv\Scripts\activate

### Install Dependencies
- pip install -r requirements.txt
---
### Run the Application
uvicorn app.main:app --reload


### Open in browser:

App: http://127.0.0.1:8000

API Docs: http://127.0.0.1:8000/docs
