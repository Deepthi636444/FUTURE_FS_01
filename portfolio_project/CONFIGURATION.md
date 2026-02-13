# Configuration Guide

This document explains the key configuration options in your portfolio website.

## Django Settings (portfolio_project/settings.py)

### Essential Settings

#### DEBUG
```python
DEBUG = True  # Set to False in production
```
- **Development:** `True` - Shows error details
- **Production:** `False` - Hides sensitive information

#### SECRET_KEY
```python
SECRET_KEY = 'django-insecure-your-secret-key-change-this-in-production'
```
- Generate a new key for production
- Keep it secret, never commit to version control
- Use environment variables in production

#### ALLOWED_HOSTS
```python
ALLOWED_HOSTS = ['*']  # Change in production
```
- **Development:** `['*']` or `['localhost', '127.0.0.1']`
- **Production:** `['yourdomain.com', 'www.yourdomain.com']`

### Database Configuration

#### SQLite (Default - Development)
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```
- Good for development and small projects
- File-based database
- No server setup required

#### MySQL
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'portfolio_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```
- Install: `pip install mysqlclient`
- Recommended for production
- Scalable and reliable

#### PostgreSQL
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'portfolio_db',
        'USER': 'portfolio_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```
- Install: `pip install psycopg2-binary`
- Excellent for production
- Most feature-rich option

### Email Configuration

#### Console Backend (Development)
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```
- Outputs emails to console
- No external email server needed
- Perfect for testing

#### SMTP Backend (Production)

**Gmail:**
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

**Custom SMTP:**
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'your-smtp-server.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-username'
EMAIL_HOST_PASSWORD = 'your-password'
DEFAULT_FROM_EMAIL = 'noreply@yourdomain.com'
```

### Static Files

#### Development
```python
STATIC_URL = '/static/'
STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'portfolio_app/static'),
]
```

#### Production
```python
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

### Media Files

```python
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

- Store user uploads (resumes, profile images)
- Configure in `urls.py` for development

### Internationalization

```python
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'UTC'
USE_I18N = True
USE_TZ = True
```

Change these for your location:
- `LANGUAGE_CODE = 'es-es'` for Spanish
- `TIME_ZONE = 'America/New_York'` for Eastern Time
- `TIME_ZONE = 'Europe/London'` for GMT

## Environment Variables (.env)

Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

Load in `settings.py`:
```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=True, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', default='localhost', cast=lambda v: [s.strip() for s in v.split(',')])
```

## Security Settings (Production)

```python
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_SECURITY_POLICY = {
    "default-src": ("'self'",),
}
```

Enable these settings for production HTTPS sites.

## Installed Apps

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'portfolio_app',  # Your app
]
```

Add new apps here after creating them.

## Middleware

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',  # For production
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]
```

Order matters! Don't rearrange without understanding implications.

## Logging Configuration

```python
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'INFO',
    },
}
```

Add logging to track errors and debugging.

## Customization Examples

### Change Admin Site Title
```python
admin.site.site_header = "My Portfolio Admin"
admin.site.site_title = "Portfolio Admin Portal"
admin.site.index_title = "Welcome to Portfolio Admin"
```

### Add Custom Template Context Processor
```python
def site_settings(request):
    return {
        'site_name': 'My Portfolio',
        'year': datetime.now().year,
    }

# Add to TEMPLATES context_processors
'context_processors': [
    # ... existing processors
    'portfolio_app.context_processors.site_settings',
]
```

### Configure CORS (If needed)
```bash
pip install django-cors-headers
```

```python
INSTALLED_APPS = [
    # ...
    'corsheaders',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    # ... other middleware
]

CORS_ALLOWED_ORIGINS = [
    "https://example.com",
    "https://subdomain.example.com",
    "http://localhost:8000",
]
```

## Production Checklist

- [ ] Set `DEBUG = False`
- [ ] Update `SECRET_KEY`
- [ ] Configure `ALLOWED_HOSTS`
- [ ] Setup SSL/HTTPS
- [ ] Configure email backend
- [ ] Set up database
- [ ] Run migrations
- [ ] Collect static files
- [ ] Setup logging
- [ ] Enable security middleware
- [ ] Configure secure cookies
- [ ] Setup monitoring
- [ ] Enable regular backups
- [ ] Test error pages (404, 500)

## Useful Commands

```bash
# Check configuration
python manage.py check

# Validate email setup
python manage.py shell
>>> from django.core.mail import send_mail
>>> send_mail('Test', 'Test message', 'from@example.com', ['to@example.com'])

# View all settings
python manage.py show_settings

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic
```

## Additional Resources

- [Django Settings Documentation](https://docs.djangoproject.com/en/4.2/ref/settings/)
- [Django Deployment Checklist](https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/)
- [Environment Variables Best Practices](https://12factor.net/config)

---

For more help, see README.md and QUICKSTART.md
