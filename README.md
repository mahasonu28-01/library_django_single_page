# Library Management — Django Single-Page Website

A beginner-friendly Django project with one page to add, search, and delete books.
It uses SQLite by default, so no separate database server is needed for local testing.

## 1. Extract the ZIP
Extract this folder somewhere easy to find, for example `Desktop\library_django_single_page`.

## 2. Open the folder in VS Code
Open the folder that contains `manage.py` (not a parent folder).

## 3. Create and activate a virtual environment (Windows PowerShell)
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```
If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## 4. Install packages
```powershell
py -m pip install -r requirements.txt
```

## 5. Create the database tables
```powershell
py manage.py migrate
```

## 6. Start the website
```powershell
py manage.py runserver
```
Open: http://127.0.0.1:8000/

## Features
- Add a book (title, author, ISBN, quantity)
- Search by title, author, or ISBN
- Delete a book
- Data is saved in `db.sqlite3`

## Optional: Django admin
Create an admin login:
```powershell
py manage.py createsuperuser
```
Then visit http://127.0.0.1:8000/admin/

## Before AWS deployment
This project is suitable as a starting point, but do not use Django's development
server (`runserver`) as the public production server. For EC2 deployment, configure
`DEBUG=False`, `ALLOWED_HOSTS`, static files, Gunicorn, and a web server such as Nginx.
Use a persistent database/storage setup and backups for real records.
