# TIZIH Django Beginners Mastery Course Repo

> A 8-hour comprehensive Django course completed over 2+ weeks, Learning & building a full-featured web application from scratch.

![Django Version](https://www.djangoproject.com/m/img/logos/django-logo-positive.png)
![Python Version](https://www.python.org/static/img/python-logo.png)
![PostgreSQL](https://img.shields.io/badge/postgresql-15-blue)
![License](https://img.shields.io/badge/license-MIT-orange)

## Screenshots

<div align="center">
  <img src="screenshots/djangoHome.png" alt="Homepage" width="800"/>
  <br/>
  <em>Learning Journey</em>
</div>

*For more screenshots, check out the [`/screenshots`](./screenshots) folder.*

## What I Learned 📚

This course covered the following Django concepts:

### Core Fundamentals
- ✅ Introduction and installation of Django
- ✅ Creating virtual environments
- ✅ Creating a new Django project
- ✅ URL routing and Django apps
- ✅ Django Template Language (DTL)

### Dynamic Content & Forms
- ✅ Sending dynamic data to template files
- ✅ Building a word counter application
- ✅ GET vs POST methods
- ✅ Implementing CSRF tokens for security

### Static & Database
- ✅ Managing static files (CSS, JS, Images)
- ✅ Introduction to Django models
- ✅ Django admin panel and database manipulation

### User Authentication
- ✅ User registration system
- ✅ User login functionality
- ✅ User logout functionality
- ✅ Dynamic URL routing

### Database Setup
- ✅ PostgreSQL setup and configuration
- ✅ Connecting PostgreSQL with Django
- ✅ Installing psycopg2 and Pillow

## 🖥️ Tech Stack 💻

| Technology | Purpose |
|------------|---------|
| Django 6.0.3 | Web Framework |
| Python 3.13 | Backend Language |
| PostgreSQL 15 | Production Database |
| SQLite | Development Database |
| HTML/CSS | Frontend Templates |
| Bootstrap | Styling |

## Project Structure

django-course-project/
├── screenshots/ # Course screenshots
├── myproject/ # Main project folder
│ ├── settings.py # Project settings
│ ├── urls.py # URL configuration
│ └── wsgi.py # Deployment entry point
├── myapp/ # Main application
│ ├── models.py # Database models
│ ├── views.py # View logic
│ ├── admin.py # Admin interface
│ └── templates/ # HTML templates
├── static/ # Static files (CSS, JS)
├── media/ # User uploaded files
├── manage.py # Django CLI tool
└── requirements.txt # Project dependencies


## Installation & Setup

### Prerequisites
- Python 3.13+ installed
- PostgreSQL installed (or use SQLite for development)

### Step 1: Clone the Repository
```bash
git clone https://github.com/TIZIHMARKP/django-beginners-course.git
cd django-course-project
```

### Step 2: Create Virtual Environment

#### Windows
python -m venv venv
venv\Scripts\activate

#### Mac/Linux
python3 -m venv venv
source venv/bin/activate

### Step 3: Install Dependencies
pip install -r requirements.txt

### Step 4: Databse Setup

#### Option A: SQLite (Development)
```
  python manage.py migrate
``` 
#### Option B: PostgreSQL (Production)

##### Update settings.py with your PostgreSQL credentials:
##### NAME: 'your_database_name'
##### USER: 'postgres'
##### PASSWORD: 'your_password'
##### HOST: 'localhost'
##### PORT: '5432'

Then run: 
```
python manage.py migrate
```

### Step 5: Create Superuser (Admin Access)
```
python manage.py createsuperuser
```
### Step 6: Create Superuser (Admin Access)
```
python manage.py runserver
```

## COURSE MODULES

### Module 1: Getting Started
- Django installation and setup

- Virtual environment creation

- First Django project

### Module 2: Core Concepts
- URL routing and views

- Django templates

- Dynamic data passing

- Static file management

### Module 3: Database & Admin
- Model creation and migrations

- Django admin interface

- Database CRUD operations

### Module 4: Authentication
- User registration system

- Login/Logout functionality

### Module 5: Advanced Topics
- Dynamic URL patterns

- PostgreSQL integration

- Form handling with CSRF protection

## Progress Timeline
- Total Course Duration: 8 hours

- Time to Complete: 2+ weeks

- Projects Built: Word counter, Static File Landing Page, User authentication system, Database-driven application

## License
This project is open source and available under the MIT License.

## Contact
For questions or suggestions, please open an issue on GitHub. 


<div align="center"> <strong>⭐ Star this repository if you found it helpful! ⭐</strong> <br/> <sub>Learning Django with ❤️ By Tizih during my Backend journey <br/> April 2026</sub> </div> 
