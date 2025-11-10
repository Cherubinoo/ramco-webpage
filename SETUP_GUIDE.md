# RIT Website - Complete Setup Guide

## 🎯 Overview

This is a modern, responsive website for Ramco Institute of Technology built with Django. The design is inspired by SRM University's modern UI/UX while maintaining the structure of the RIT website.

## ✨ Features

- **Modern SRM-Style Design**: Clean, professional UI with smooth animations
- **Fully Responsive**: Works perfectly on desktop, tablet, and mobile
- **Complete Content Management**: Easy-to-use admin panel
- **Department Management**: Individual pages for each department
- **Faculty Profiles**: Detailed faculty information with photos
- **Achievements Tracking**: Awards and achievements by year
- **Professional Societies**: ISTE and other professional bodies
- **Placement Statistics**: Comprehensive placement data
- **News & Events**: Latest updates and happenings
- **Alumni Stories**: Success stories of graduates
- **Infrastructure**: Campus facilities showcase
- **Contact System**: Contact form and information

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git (optional)

## 🚀 Quick Start (Windows)

### Method 1: Using the Automated Script

1. **Run the setup script**:
   ```bash
   start.bat
   ```

2. **Create a superuser**:
   ```bash
   python manage.py createsuperuser
   ```
   - Enter username, email, and password when prompted

3. **Start the development server**:
   ```bash
   python manage.py runserver
   ```

4. **Access the website**:
   - Website: http://localhost:8000
   - Admin Panel: http://localhost:8000/admin

### Method 2: Manual Setup

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

2. **Activate the virtual environment**:
   ```bash
   venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Create .env file**:
   ```bash
   copy .env.example .env
   ```

5. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Setup initial data**:
   ```bash
   python setup.py
   ```

7. **Collect static files**:
   ```bash
   python manage.py collectstatic --noinput
   ```

8. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```

9. **Run the server**:
   ```bash
   python manage.py runserver
   ```

## 📁 Project Structure

```
rit_website/
├── core/                      # Main application
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── urls.py               # URL routing
│   └── admin.py              # Admin configuration
├── rit_website/              # Project settings
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI configuration
├── templates/                # HTML templates
│   ├── base.html            # Base template
│   ├── home.html            # Homepage
│   ├── about.html           # About page
│   ├── departments/         # Department templates
│   ├── societies/           # Society templates
│   └── ...
├── static/                   # Static files
│   ├── css/                 # Stylesheets
│   ├── js/                  # JavaScript files
│   └── images/              # Images
├── media/                    # User-uploaded files
├── manage.py                # Django management script
├── setup.py                 # Initial data setup
├── requirements.txt         # Python dependencies
└── README.md               # Project documentation
```

## 🎨 Design Features

### Color Scheme
- Primary Blue: `#0066cc`
- Secondary Orange: `#ff6b35`
- Dark Blue: `#003366`
- Light Blue: `#e6f2ff`

### Typography
- Font Family: Inter (Google Fonts)
- Modern, clean, and highly readable

### UI Components
- Gradient hero sections
- Card-based layouts
- Smooth hover effects
- Animated statistics
- Responsive navigation
- Modern buttons and forms

## 📊 Content Management

### Admin Panel Features

1. **Homepage Management**
   - Hero section content
   - Vision and mission
   - About section
   - Quick link cards

2. **Department Management**
   - Department details
   - HOD information
   - Vision and mission
   - Labs and facilities
   - Value-added courses
   - Faculty members
   - Achievements
   - Department clubs

3. **Faculty Management**
   - Personal information
   - Qualifications
   - Experience
   - Publications
   - Photos

4. **Achievements**
   - Awards and recognitions
   - Student achievements
   - Faculty achievements
   - Team achievements

5. **Professional Societies**
   - Society details
   - Objectives and benefits
   - Committee members
   - Events

6. **Placements**
   - Yearly statistics
   - Recruiter information
   - Package details

7. **Infrastructure**
   - Facility details
   - Capacity information
   - Features and usage

8. **News & Events**
   - Latest news
   - Upcoming events
   - Event details

9. **Alumni**
   - Success stories
   - Testimonials
   - Current positions

## 🔧 Customization

### Changing Colors

Edit `static/css/style.css`:
```css
:root {
    --primary-color: #0066cc;      /* Change primary color */
    --secondary-color: #ff6b35;    /* Change secondary color */
    --dark-blue: #003366;          /* Change dark blue */
}
```

### Adding New Pages

1. Create a view in `core/views.py`
2. Add URL pattern in `core/urls.py`
3. Create template in `templates/`

### Modifying Templates

All templates are in the `templates/` directory. Edit them to customize the layout and content.

## 📱 Responsive Design

The website is fully responsive and works on:
- Desktop (1200px+)
- Tablet (768px - 1199px)
- Mobile (< 768px)

## 🔒 Security

- CSRF protection enabled
- SQL injection prevention
- XSS protection
- Secure password hashing
- Environment variables for sensitive data

## 📈 Performance

- Optimized images
- Minified CSS/JS (in production)
- Lazy loading for images
- Efficient database queries
- Static file compression

## 🐛 Troubleshooting

### Issue: Port already in use
```bash
# Use a different port
python manage.py runserver 8080
```

### Issue: Static files not loading
```bash
python manage.py collectstatic --clear
python manage.py collectstatic
```

### Issue: Database errors
```bash
# Delete db.sqlite3 and migrations, then:
python manage.py makemigrations
python manage.py migrate
python setup.py
```

## 📝 Adding Content

### Adding a New Department

1. Go to Admin Panel → Departments → Add Department
2. Fill in all required fields
3. Add faculty members, labs, and courses
4. Upload department banner image

### Adding News/Events

1. Go to Admin Panel → News & Events → Add News Event
2. Select event type (News, Event, Workshop, etc.)
3. Add title, description, and image
4. Mark as featured to show on homepage

### Adding Achievements

1. Go to Admin Panel → Achievements → Add Achievement
2. Select category (Student, Faculty, Team, Institute)
3. Add award details and recipient information
4. Associate with department if applicable

## 🚀 Deployment

### For Production:

1. **Update settings**:
   - Set `DEBUG = False` in .env
   - Add your domain to `ALLOWED_HOSTS`
   - Set a strong `SECRET_KEY`

2. **Collect static files**:
   ```bash
   python manage.py collectstatic
   ```

3. **Use a production server**:
   - Gunicorn (recommended)
   - uWSGI
   - Waitress

4. **Set up a database**:
   - PostgreSQL (recommended)
   - MySQL
   - SQLite (development only)

5. **Configure web server**:
   - Nginx (recommended)
   - Apache

## 📞 Support

For issues or questions:
- Check the Django documentation: https://docs.djangoproject.com/
- Review the code comments
- Check the admin panel help text

## 🎓 Learning Resources

- Django Tutorial: https://docs.djangoproject.com/en/4.2/intro/tutorial01/
- Python Documentation: https://docs.python.org/3/
- HTML/CSS/JS: https://developer.mozilla.org/

## 📄 License

This project is created for Ramco Institute of Technology.

## 🙏 Credits

- Django Framework
- Inter Font (Google Fonts)
- Font Awesome Icons
- Modern UI/UX inspired by SRM University

---

**Happy Coding! 🚀**
