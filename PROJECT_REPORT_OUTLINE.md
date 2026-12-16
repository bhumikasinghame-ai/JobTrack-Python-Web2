# Project Report Outline – JobTrack

## 1. Title
JobTrack – Internship & Job Application Management System

## 2. Abstract
JobTrack is a web-based application designed to help students manage internship and job applications in one place. Users can create an account, add application details, update application status, search records and view a summary dashboard. The application is developed using Python Flask and SQLite.

## 3. Problem Statement
Students often apply to multiple internships and jobs and may find it difficult to remember company names, roles, application dates and selection status. JobTrack provides a centralized platform to organize this information.

## 4. Objectives
- Build a simple and user-friendly web application.
- Store application details in a database.
- Implement CRUD operations.
- Provide search and status filtering.
- Display application statistics.

## 5. Technology Stack
Python, Flask, SQLite, HTML5, CSS3, Bootstrap.

## 6. Modules
1. User Registration and Login
2. Dashboard
3. Add Application
4. View and Search Applications
5. Edit Application
6. Delete Application
7. Status Tracking

## 7. Database Design
### users
- id – Primary key
- name
- email – Unique
- password – Hashed password

### applications
- id – Primary key
- user_id – Foreign key
- company
- role
- application_date
- status
- notes

## 8. Future Scope
- Email reminders for interview dates.
- Resume upload.
- Export application history to CSV/PDF.
- Deploy the project online.
- Add charts for application analytics.

## 9. Conclusion
JobTrack demonstrates how Python Flask can be used to build a database-driven web application with authentication and CRUD functionality. It helps students organize and monitor their internship and job applications.
