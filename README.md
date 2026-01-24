# Chapter 18 Django Projects

This repository contains the Chapter 18 Django projects from Python Crash Course, 3rd Edition. Each project is a separate Django application with its own database.

## Projects Included

- **learning_log** – Topic & entry tracking project  
- **meal_planner** – Simple meal planning project  
- **pizzeria_project** – Pizzeria website project  



## Prerequisites

- Python 3.10+ installed  
- Git installed (for cloning the repo)  



## Setup Instructions

### 1. Clone the repository

cmd

git clone https://github.com/Dennis366/Chapter-18-projects.git


cd Chapter-18-projects

 **2. Create and activate a virtual environment**

cmd

python -m venv venv


venv\Scripts\activate.bat

**3. Install project dependencies**

cmd

pip install -r requirements.txt

**if the requirements.txt file is missing:**

cmd

pip install django


pip freeze > requirements.txt

 **4. Run a project**

Each project has its own manage.py and must be run separately.

**Example: Learning Log**

cmd

cd learning_log


python manage.py migrate


python manage.py createsuperuser    (create an admin account)


python manage.py runserver

**Open your browser to:**

http://127.0.0.1:8000/

 **5. Access the admin site**

http://127.0.0.1:8000/admin

Log in with the superuser account you created

You can add topics, entries, etc.

**Note:** For initial exercises, the homepage may not display the added data yet — this is normal.

 **6. Switching projects**

stop the server (Ctrl + C) and navigate to another project:

cmd


cd meal_planner


python manage.py migrate


python manage.py createsuperuser


python manage.py runserver

**Repeat for pizzeria_project.**
