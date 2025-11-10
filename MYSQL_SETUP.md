# MySQL Database Setup Guide

## ✅ Database Configuration Complete!

Your Django project is now configured to use **MySQL database** instead of SQLite.

---

## 📊 Database Details

- **Database Name**: `rit_webpage`
- **Database Engine**: MySQL
- **Host**: localhost
- **Port**: 3306
- **User**: root (default)

---

## 🔧 What Was Done

1. ✅ Added `mysqlclient` to requirements.txt
2. ✅ Updated Django settings to use MySQL
3. ✅ Configured database connection with environment variables
4. ✅ Ran all migrations to create tables in MySQL
5. ✅ Populated database with initial data

---

## 📁 Database Tables Created

### Core Tables (50+ tables)
- **Homepage & Cards**
- **Announcements** (NEW!)
- **Departments** (6 pre-configured)
- **Faculty Members**
- **Achievements**
- **Professional Societies**
- **Placement Records**
- **Infrastructure**
- **News & Events**
- **Alumni Stories**
- **Research Data**
- **IIIC Information**
- **IDEA Lab**
- **And 30+ more...**

---

## 🎯 Environment Configuration

The database settings are configured in `.env` file:

```env
# MySQL Database Configuration
DB_NAME=rit_webpage
DB_USER=root
DB_PASSWORD=your_password_here
DB_HOST=localhost
DB_PORT=3306
```

**Note**: If you need to change the database password, update the `.env` file.

---

## 🔐 Security Best Practices

1. **Never commit `.env` file** to version control
2. **Use strong passwords** for production
3. **Create a dedicated MySQL user** for the application
4. **Grant only necessary permissions**

### Creating a Dedicated MySQL User:

```sql
-- Login to MySQL as root
mysql -u root -p

-- Create database (already exists)
CREATE DATABASE IF NOT EXISTS rit_webpage CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- Create dedicated user
CREATE USER 'rit_user'@'localhost' IDENTIFIED BY 'your_secure_password';

-- Grant permissions
GRANT ALL PRIVILEGES ON rit_webpage.* TO 'rit_user'@'localhost';

-- Apply changes
FLUSH PRIVILEGES;

-- Exit
EXIT;
```

Then update your `.env` file:
```env
DB_USER=rit_user
DB_PASSWORD=your_secure_password
```

---

## 📊 Accessing the Database

### Via phpMyAdmin:
1. Open phpMyAdmin in your browser
2. Login with your MySQL credentials
3. Select `rit_webpage` database
4. View all tables and data

### Via MySQL Command Line:
```bash
mysql -u root -p
USE rit_webpage;
SHOW TABLES;
```

---

## 🔄 Database Backup

### Backup Command:
```bash
mysqldump -u root -p rit_webpage > backup_rit_webpage.sql
```

### Restore Command:
```bash
mysql -u root -p rit_webpage < backup_rit_webpage.sql
```

---

## 🚀 Next Steps

1. **Create Superuser**:
   ```bash
   python manage.py createsuperuser
   ```

2. **Start Server**:
   ```bash
   python manage.py runserver
   ```

3. **Access Admin Panel**:
   - URL: http://localhost:8000/admin
   - Add announcements, content, images, etc.

4. **Add Announcements**:
   - Go to Admin Panel → Announcements
   - Create new announcements
   - Mark important ones with the "Important" flag
   - Add attachments if needed

---

## 📝 Database Schema

### Key Models:

#### Announcement Model
```python
- title: CharField (200)
- content: TextField
- date: DateField (auto)
- is_active: Boolean
- is_important: Boolean
- link: URLField (optional)
- attachment: FileField (optional)
- order: IntegerField
```

#### Homepage Model
- Institute information
- Vision & Mission
- Hero section content

#### Department Model
- Department details
- HOD information
- Programs & Labs
- Faculty members

#### And 30+ more models...

---

## 🎨 New Features Added

### 1. Video Background
- Campus video plays in hero section
- Located at: `media/videos/rit-campus.mp4`
- Autoplay, muted, looping

### 2. Announcements Section
- Displays on homepage
- Important announcements highlighted
- Date display with day/month
- Attachment download support
- External link support
- Responsive design

---

## 🔧 Troubleshooting

### Issue: Can't connect to MySQL
**Solution**: 
- Check if MySQL service is running
- Verify credentials in `.env` file
- Check if database `rit_webpage` exists

### Issue: mysqlclient installation error
**Solution**:
```bash
# Windows: Install Visual C++ Build Tools
# Or use: pip install pymysql
# Then add to settings.py:
import pymysql
pymysql.install_as_MySQLdb()
```

### Issue: Migration errors
**Solution**:
```bash
python manage.py migrate --run-syncdb
```

---

## 📊 Database Statistics

- **Total Models**: 50+
- **Total Tables**: 50+
- **Pre-configured Departments**: 6
- **Initial Data**: Homepage, Cards, Contact Info
- **Admin Interfaces**: 50+

---

## 🎉 Success!

Your RIT website is now running on MySQL database with:
- ✅ All tables created
- ✅ Initial data loaded
- ✅ Video background configured
- ✅ Announcements feature added
- ✅ 50+ models ready to use
- ✅ Complete admin panel

**Access your database in phpMyAdmin**: `rit_webpage`

---

## 📞 Support

For database-related issues:
1. Check MySQL error logs
2. Verify connection settings
3. Ensure MySQL service is running
4. Check user permissions

---

**Database successfully migrated from SQLite to MySQL!** 🎊
