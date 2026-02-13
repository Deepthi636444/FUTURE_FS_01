# Quick Start Guide - Portfolio Website

Get your portfolio website up and running in 5 minutes!

## Pre-requisites
- Python 3.8+ installed
- pip installed
- A text editor or IDE

## Step-by-Step Setup

### 1️⃣ Navigate to Project Directory
```bash
cd portfolio_project
```

### 2️⃣ Create Virtual Environment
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

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Setup Database
```bash
python manage.py migrate
```

### 5️⃣ Create Admin Account
```bash
python manage.py createsuperuser
```
Enter your desired username, email, and password.

### 6️⃣ Start Development Server
```bash
python manage.py runserver
```

✅ **You're done!** Open your browser and visit:
- **Website:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin

## Adding Your Content

### 1. Login to Admin Panel
1. Go to http://127.0.0.1:8000/admin
2. Enter your superuser username and password

### 2. Add Your Portfolio Information
1. Click on "Portfolio Infos"
2. Click "Add Portfolio Info"
3. Fill in:
   - Your Name
   - Your Title/Role
   - Biography
   - Email & Phone
   - Profile Image (optional)
   - Resume PDF (optional)
   - Social Media Links
4. Click "Save"

### 3. Add Your Skills
1. Click on "Skills"
2. Click "Add Skill"
3. Fill in:
   - Skill Name (e.g., Python, React, Django)
   - Proficiency (0-100)
   - Category (Backend, Frontend, Database, Tools)
4. Click "Save"
5. Repeat for all your skills

### 4. Add Your Projects
1. Click on "Projects"
2. Click "Add Project"
3. Fill in:
   - Project Title
   - Description
   - Technologies (comma-separated, e.g., "Python, Django, PostgreSQL")
   - GitHub Link
   - Live Demo Link (optional)
   - Project Image (optional)
   - Mark as Featured (✓ to show on home page)
4. Click "Save"
5. Repeat for all your projects

### 5. View Your Portfolio
1. Go to http://127.0.0.1:8000/
2. Click through different sections
3. Keep admin panel open for quick edits

## Email Setup (Optional)

### For Testing (Development)
Emails are already sent to console. Check your terminal after contact form submission.

### To Send Real Emails (Gmail)
1. Enable 2-Step Verification on your Google Account
2. Generate App Password: https://myaccount.google.com/apppasswords
3. Update `portfolio_project/settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'  # From step 2
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

4. Restart the server

## Common Commands

### Collect Static Files
```bash
python manage.py collectstatic
```

### Run Tests
```bash
python manage.py test
```

### Check for Issues
```bash
python manage.py check
```

### Reset Database (⚠️ Careful!)
```bash
# Delete db.sqlite3 file
rm db.sqlite3  # macOS/Linux
del db.sqlite3  # Windows

# Recreate database
python manage.py migrate
python manage.py createsuperuser
```

### Create Sample Data
```bash
python manage.py shell

# In the Django shell:
from portfolio_app.models import PortfolioInfo, Project, Skill

# Add portfolio info
PortfolioInfo.objects.create(
    name="Your Name",
    title="Full Stack Developer",
    bio="A passionate developer...",
    email="your@email.com"
)

# Add a skill
Skill.objects.create(
    name="Python",
    proficiency=90,
    category="backend"
)

# Add a project
Project.objects.create(
    title="My Project",
    description="Amazing project...",
    technologies="Python, Django",
    is_featured=True
)
```

## File Structure Quick Reference

```
portfolio_project/
├── manage.py              # Run commands here
├── db.sqlite3            # Your database
├── portfolio_app/
│   ├── templates/        # Your website pages
│   └── static/css        # Styling
└── portfolio_project/
    └── settings.py       # Configuration
```

## Customization Tips

### Change Colors
Edit `portfolio_app/static/css/style.css` line 8-15 for colors.

### Change Text
Edit the HTML files in `portfolio_app/templates/`

### Add More Skills/Projects
Just use the admin panel!

### Change Footer Text
Edit `base.html` template footer section

## Troubleshooting

**Problem:** Port 8000 is already in use
```bash
python manage.py runserver 8001
```

**Problem:** Static files not showing
```bash
python manage.py collectstatic --noinput
```

**Problem:** Database error
```bash
python manage.py migrate --run-syncdb
```

**Problem:** ModuleNotFoundError
```bash
pip install -r requirements.txt
```

## Ready to Deploy?

Once you're happy with your portfolio:

1. Read `README.md` for detailed deployment instructions
2. Choose a hosting platform:
   - **PythonAnywhere** (easiest, free tier available)
   - **Render** (modern, free tier available)
   - **Heroku** (popular, paid)
   - **AWS** (scalable)

3. Follow deployment section in README.md

## Need Help?

Check the README.md file for:
- Detailed setup instructions
- Deployment guides
- Troubleshooting section
- Security checklist

## What's Next?

- [ ] Customize your information in admin panel
- [ ] Add your profile picture
- [ ] Add your resume PDF
- [ ] Add your projects
- [ ] Test the contact form
- [ ] Customize colors and styling
- [ ] Deploy to production

Enjoy your new portfolio! 🎉
