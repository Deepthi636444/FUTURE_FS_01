# Personal Professional Portfolio Website

A full-stack professional portfolio website built with Django, featuring a modern responsive design, project showcase, skills display, and contact management system.

## Features

### Core Features
- ✅ Home page with introduction and featured projects
- ✅ About section with education, skills, and career objective
- ✅ Projects section with descriptions, technologies, and links
- ✅ Resume section with downloadable PDF
- ✅ Contact page with functional contact form
- ✅ Responsive design for all devices
- ✅ SEO optimization with meta tags

### Technical Features
- Django MTV architecture with models, views, and templates
- SQLite database (configurable to MySQL/PostgreSQL)
- Django admin panel for content management
- Contact form with email notifications
- Skills progress bars with proficiency levels
- Pagination for projects
- Smooth scrolling and animations
- Social media links integration
- Professional CSS styling with Bootstrap
- Interactive JavaScript functionality

## Project Structure

```
portfolio_project/
├── portfolio_project/          # Django project settings
│   ├── settings.py            # Configuration
│   ├── urls.py               # URL routing
│   ├── wsgi.py               # WSGI configuration
│   └── __init__.py
│
├── portfolio_app/             # Django application
│   ├── migrations/           # Database migrations
│   ├── templates/            # HTML templates
│   │   ├── base.html        # Base template
│   │   ├── home.html        # Home page
│   │   ├── about.html       # About page
│   │   ├── projects.html    # Projects page
│   │   ├── resume.html      # Resume page
│   │   ├── contact.html     # Contact page
│   │   └── 404.html         # Error page
│   │
│   ├── static/               # Static files
│   │   ├── css/
│   │   │   └── style.css    # Main stylesheet
│   │   └── js/
│   │       └── script.js    # JavaScript functionality
│   │
│   ├── media/               # User uploads (profiles, resumes)
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # App URL routing
│   ├── forms.py            # Contact form
│   ├── admin.py            # Admin interface
│   └── apps.py             # App configuration
│
├── db.sqlite3              # Database file
├── manage.py              # Django management
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone/Download the Project

```bash
cd portfolio_project
```

### Step 2: Create and Activate Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DATABASE_ENGINE=django.db.backends.sqlite3
DATABASE_NAME=db.sqlite3
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
DEFAULT_FROM_EMAIL=noreply@portfolio.com
```

For production, use:
```env
DEBUG=False
SECRET_KEY=your-production-secret-key
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Step 5: Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 6: Create Superuser (Admin)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 7: Collect Static Files

```bash
python manage.py collectstatic --noinput
```

### Step 8: Run Development Server

```bash
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` in your browser.

## Database Models

### Project Model
```python
- title: CharField (max_length=200)
- description: TextField
- technologies: CharField (CSV format)
- github_link: URLField (optional)
- live_link: URLField (optional)
- image: ImageField (optional)
- is_featured: BooleanField
- created_date: DateTimeField
- updated_date: DateTimeField
```

### ContactMessage Model
```python
- name: CharField (max_length=100)
- email: EmailField
- message: TextField
- created_date: DateTimeField
- is_read: BooleanField
```

### Skill Model
```python
- name: CharField (max_length=100)
- proficiency: IntegerField (0-100)
- category: CharField (backend, frontend, tools, database)
```

### PortfolioInfo Model
```python
- name: CharField
- title: CharField
- bio: TextField
- profile_image: ImageField
- email: EmailField
- phone: CharField
- location: CharField
- linkedin_url: URLField
- github_url: URLField
- twitter_url: URLField
- resume_pdf: FileField
```

## Admin Panel Setup

1. Go to `http://localhost:8000/admin`
2. Login with your superuser credentials
3. Add your portfolio information:
   - Your name, title, bio
   - Profile picture and resume
   - Social media links
4. Add projects with descriptions and links
5. Add skills with proficiency levels
6. Monitor contact messages

## Email Configuration

### Development (Console Output)
Emails are printed to console. No setup needed.

### Gmail (Production)
1. Enable 2-factor authentication
2. Generate app password: https://myaccount.google.com/apppasswords
3. Update `.env`:
```env
EMAIL_HOST=smtp.gmail.com
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Custom SMTP
Update `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'your-smtp-host'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email'
EMAIL_HOST_PASSWORD = 'your-password'
```

## Deployment Guide

### Option 1: PythonAnywhere

1. **Create Account**
   - Go to PythonAnywhere.com
   - Sign up for a free account

2. **Upload Project**
   - Use 'Files' section to upload your project
   - Or use git: Clone from GitHub repository

3. **Setup Virtual Environment**
   - Create new virtualenv (Python 3.9)
   - Pip install from requirements.txt

4. **Configure Web App**
   - Create new web app
   - Choose "Manual configuration"
   - Set Python 3.9 virtualenv
   - Update WSGI configuration file:

```python
import os
import sys

path = '/home/yourusername/portfolio_project'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio_project.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

5. **Database Setup**
   - Run: `python manage.py migrate`
   - Create superuser: `python manage.py createsuperuser`

6. **Static Files**
   - Run: `python manage.py collectstatic`
   - Map `/static/` to `/home/yourusername/portfolio_project/staticfiles/`

7. **Configure Settings**
   - Update `ALLOWED_HOSTS` in settings.py
   - Set `DEBUG = False`
   - Use strong SECRET_KEY

8. **Reload Web App**
   - Click 'Reload' button in Web tab

### Option 2: Render.com

1. **Prepare Project**
   - Ensure all files are committed to GitHub
   - Create `runtime.txt`:
   ```
   python-3.11.6
   ```

2. **Create Render Account**
   - Go to Render.com
   - Connect GitHub repository

3. **Create New Web Service**
   - Connect your GitHub repo
   - Environment: Python
   - Build Command: `pip install -r requirements.txt && python manage.py migrate && python manage.py collectstatic --noinput`
   - Start Command: `gunicorn portfolio_project.wsgi:application`

4. **Environment Variables**
   - Add in Render dashboard:
   ```
   DEBUG=False
   SECRET_KEY=your-production-key
   ALLOWED_HOSTS=your-domain.onrender.com
   STATICFILES_STORAGE=whitenoise.storage.CompressedManifestStaticFilesStorage
   ```

5. **Database**
   - Use PostgreSQL addon (free tier available)
   - Update `DATABASES` in settings.py

6. **Static Files Setup**
   - Install whitenoise: `pip install whitenoise`
   - Add to middleware in settings.py:
   ```python
   MIDDLEWARE = [
       'whitenoise.middleware.WhiteNoiseMiddleware',
       # ... other middleware
   ]
   ```

7. **Deploy**
   - Push to GitHub
   - Render auto-deploys on push

### Option 3: Heroku

1. **Install Heroku CLI**
   ```bash
   # Windows
   choco install heroku-cli
   
   # macOS
   brew tap heroku/brew && brew install heroku
   ```

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create Heroku App**
   ```bash
   heroku create your-app-name
   ```

4. **Add PostgreSQL**
   ```bash
   heroku addons:create heroku-postgresql:hobby-dev
   ```

5. **Create Procfile**
   ```
   web: gunicorn portfolio_project.wsgi
   release: python manage.py migrate
   ```

6. **Set Environment Variables**
   ```bash
   heroku config:set DEBUG=False
   heroku config:set SECRET_KEY=your-secret-key
   heroku config:set ALLOWED_HOSTS=your-app.herokuapp.com
   ```

7. **Deploy**
   ```bash
   git push heroku main
   ```

### Option 4: AWS (EC2)

1. **Launch EC2 Instance**
   - Ubuntu 20.04 LTS
   - Open port 80, 443, 22

2. **SSH into Instance**
   ```bash
   ssh -i your-key.pem ubuntu@your-instance-ip
   ```

3. **Install Dependencies**
   ```bash
   sudo apt update && sudo apt upgrade -y
   sudo apt install python3-pip python3-venv postgresql postgresql-contrib nginx -y
   ```

4. **Setup Project**
   ```bash
   git clone your-repo
   cd portfolio_project
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

5. **Configure PostgreSQL**
   ```bash
   sudo -u postgres psql
   CREATE DATABASE portfolio_db;
   CREATE USER portfolio_user WITH PASSWORD 'strong_password';
   GRANT ALL PRIVILEGES ON DATABASE portfolio_db TO portfolio_user;
   ```

6. **Run Migrations**
   ```bash
   python manage.py migrate
   python manage.py collectstatic --noinput
   ```

7. **Configure Nginx**
   - Create `/etc/nginx/sites-available/portfolio`
   - Configure as reverse proxy
   - Enable site and restart Nginx

8. **Setup Gunicorn Service**
   - Create systemd service file
   - Start gunicorn service

## Customization

### Change Colors
Edit `/portfolio_app/static/css/style.css`:
```css
:root {
    --primary-color: #0d6efd;      /* Change this */
    --secondary-color: #6c757d;    /* Change this */
    --success-color: #198754;      /* Change this */
}
```

### Add More Pages
1. Create template in `/portfolio_app/templates/`
2. Create view in `/portfolio_app/views.py`
3. Add URL in `/portfolio_app/urls.py`

### Customize Contact Form
Edit `/portfolio_app/forms.py` to add more fields

### Change Resume Section Content
Edit `/portfolio_app/templates/resume.html`

## Security Checklist

- [ ] Change `SECRET_KEY` in production
- [ ] Set `DEBUG = False`
- [ ] Use HTTPS (SSL certificate)
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Use environment variables for sensitive data
- [ ] Enable CSRF protection
- [ ] Set secure cookies
- [ ] Use strong password for admin
- [ ] Regular database backups
- [ ] Monitor error logs
- [ ] Update Django and dependencies regularly

## Troubleshooting

### Migration Errors
```bash
python manage.py makemigrations --empty portfolio_app --name fix_issue
python manage.py migrate
```

### Static Files Not Loading
```bash
python manage.py collectstatic --clear --noinput
```

### Database Error
```bash
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

### Port Already in Use
```bash
python manage.py runserver 8001
```

## Support & Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap Documentation](https://getbootstrap.com/docs/)
- [PythonAnywhere Help](https://help.pythonanywhere.com/)
- [Render Deployment Guide](https://render.com/docs)

## License

This project is open source and available under the MIT License.

## Author

Created as a comprehensive portfolio solution for professionals and developers.

---

**Happy Coding! 🚀**

For more help, refer to Django documentation or contact support.
