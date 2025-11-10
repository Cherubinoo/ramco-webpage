# 🚀 Quick Start Guide

## Step 1: Run the Setup Script

Double-click `start.bat` or run in terminal:
```bash
start.bat
```

This will:
- Create virtual environment
- Install all dependencies
- Run database migrations
- Setup initial data
- Collect static files

## Step 2: Create Admin User

```bash
python manage.py createsuperuser
```

Enter:
- Username: admin
- Email: admin@rit.edu (or any email)
- Password: (choose a strong password)

## Step 3: Start the Server

```bash
python manage.py runserver
```

## Step 4: Access the Website

- **Website**: http://localhost:8000
- **Admin Panel**: http://localhost:8000/admin

## Step 5: Add Content via Admin Panel

1. Login to admin panel with your superuser credentials
2. Add/edit content:
   - Homepage content
   - Departments
   - Faculty members
   - News & Events
   - Achievements
   - And more...

## That's it! 🎉

Your RIT website is now running with a modern SRM-style design!

## Need Help?

Check `SETUP_GUIDE.md` for detailed documentation.
