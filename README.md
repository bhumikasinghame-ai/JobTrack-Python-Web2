# JobTrack – Internship & Job Application Management System

A beginner-friendly Python web development project built with Flask, SQLite, HTML, CSS and Bootstrap.

## Features
- User registration and login
- Password hashing
- Add, view, edit and delete applications (CRUD)
- Application status tracking
- Search by company or role
- Filter by application status
- Dashboard summary cards
- Each user can access only their own applications

## Requirements
- Python 3.9 or later
- VS Code (recommended)
- Internet connection for Bootstrap CDN styling

## How to run on Windows

1. Extract the ZIP file.
2. Open the `JobTrack_Python_Web_Project` folder in VS Code.
3. Open Terminal and run:

```bash
python -m venv venv
venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```

4. Open this address in your browser:

`http://127.0.0.1:5000`

5. Register a new account and start adding sample applications.

The SQLite database file `jobtrack.db` is created automatically when the app starts.

## Suggested test data
- Company: Infosys | Role: Python Intern | Status: Applied
- Company: Wipro | Role: Web Developer Intern | Status: Interview
- Company: TCS | Role: Graduate Trainee | Status: Selected

## Project modules
- Authentication: registration, login, logout
- Application management: create, read, update and delete
- Dashboard: counts, search and status filtering
- Database: users and applications tables

## Important before submission
- Change `app.secret_key` in `app.py` to a private random value.
- Run and test the application yourself.
- Add your own name, college, screenshots and project explanation to your submission report.
- Do not claim deployment or features that you have not actually completed.
- For production deployment, turn off Flask debug mode and use a production WSGI server.
