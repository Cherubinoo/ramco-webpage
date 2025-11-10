# RIT Website - Django Implementation

A modern, responsive website for Ramco Institute of Technology built with Django, featuring SRM-style UI/UX.

## Features

- Modern, responsive design inspired by SRM University
- Complete department management system
- Faculty profiles and achievements
- Professional societies and clubs
- Placement statistics
- News and events management
- Admin panel for easy content management

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

3. Create superuser:
```bash
python manage.py createsuperuser
```

4. Load initial data (optional):
```bash
python manage.py loaddata initial_data.json
```

5. Run the development server:
```bash
python manage.py runserver
```

6. Visit http://localhost:8000

## Admin Panel

Access the admin panel at http://localhost:8000/admin to manage:
- Homepage content
- Departments
- Faculty members
- Achievements
- Professional societies
- Placements
- Infrastructure
- And more...

## Structure

- `rit_website/` - Main Django project
- `core/` - Core app with models and views
- `templates/` - HTML templates
- `static/` - CSS, JS, and images
"# ramco-webpage" 
