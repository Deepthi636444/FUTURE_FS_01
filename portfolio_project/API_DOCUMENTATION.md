# API & Models Documentation

## Overview

Complete reference for all models, views, forms, and API-like endpoints in your portfolio application.

---

## Models

### 1. PortfolioInfo

Stores your personal portfolio information.

**Fields:**
- `name` (CharField, max_length=100) - Your name
- `title` (CharField, max_length=150) - Your professional title/role
- `bio` (TextField) - Your biography/about text
- `profile_image` (ImageField) - Your profile picture
- `email` (EmailField) - Contact email
- `phone` (CharField, max_length=20, optional) - Phone number
- `location` (CharField, max_length=100, optional) - Your location
- `linkedin_url` (URLField, optional) - LinkedIn profile link
- `github_url` (URLField, optional) - GitHub profile link
- `twitter_url` (URLField, optional) - Twitter profile link
- `resume_pdf` (FileField, optional) - Your resume PDF
- `updated_date` (DateTimeField) - Last update timestamp

**Methods:**
```python
def __str__(self):
    return f"{self.name}'s Portfolio"
```

**Admin:**
- Limit to one entry
- Group fields by section (Personal, Social, Resume)
- Read-only updated_date

**Example Usage:**
```python
from portfolio_app.models import PortfolioInfo

# Get portfolio info
portfolio = PortfolioInfo.objects.first()
print(portfolio.name)  # Output: "Your Name"
print(portfolio.title)  # Output: "Full Stack Developer"
```

---

### 2. Project

Represents a single project in your portfolio.

**Fields:**
- `title` (CharField, max_length=200) - Project name
- `description` (TextField) - Project description
- `technologies` (CharField, max_length=300) - CSV format: "Python, Django, PostgreSQL"
- `github_link` (URLField, optional) - GitHub repository link
- `live_link` (URLField, optional) - Live demo/deployed link
- `image` (ImageField, optional) - Project screenshot/image
- `created_date` (DateTimeField) - Creation timestamp (auto)
- `updated_date` (DateTimeField) - Update timestamp (auto)
- `is_featured` (BooleanField, default=False) - Show on home page

**Ordering:** By creation date (newest first)

**Methods:**
```python
def __str__(self):
    return self.title
```

**QuerySet Examples:**
```python
# Get all featured projects
featured = Project.objects.filter(is_featured=True)

# Get recent projects
recent = Project.objects.all()[:5]

# Get projects by technology
django_projects = Project.objects.filter(
    technologies__icontains='Django'
)
```

**Admin Features:**
- List view: title, creation date, featured status
- Search: title, description, technologies
- Filter: by date, featured status
- Display fields grouped in fieldsets

---

### 3. ContactMessage

Stores contact form submissions.

**Fields:**
- `name` (CharField, max_length=100) - Sender's name
- `email` (EmailField) - Sender's email
- `message` (TextField) - Message content
- `created_date` (DateTimeField) - Submission timestamp (auto)
- `is_read` (BooleanField, default=False) - Read status

**Methods:**
```python
def __str__(self):
    return f"Message from {self.name} - {self.created_date.strftime('%Y-%m-%d %H:%M')}"
```

**QuerySet Examples:**
```python
# Get unread messages
unread = ContactMessage.objects.filter(is_read=False)

# Get messages from today
from django.utils import timezone
today = timezone.now().date()
today_messages = ContactMessage.objects.filter(
    created_date__date=today
)

# Get messages by sender
user_messages = ContactMessage.objects.filter(email='user@example.com')
```

**Admin Features:**
- List view: sender name, email, date, read status
- Action: Mark messages as read
- Search: name, email, message
- Read-only fields: created_date, name, email, message
- Prevent adding new messages from admin

---

### 4. Skill

Represents technical skills with proficiency levels.

**Fields:**
- `name` (CharField, max_length=100) - Skill name (e.g., "Python")
- `proficiency` (IntegerField, default=50) - Skill level 0-100
- `category` (CharField) - Choices:
  - `'backend'` - Backend Development
  - `'frontend'` - Frontend Development
  - `'tools'` - Tools & Technologies
  - `'database'` - Database

**Ordering:** By category, then proficiency (high to low)

**Methods:**
```python
def __str__(self):
    return self.name
```

**QuerySet Examples:**
```python
# Get all backend skills
backend_skills = Skill.objects.filter(category='backend')

# Get skills by proficiency
advanced = Skill.objects.filter(proficiency__gte=80)

# Get skills by proficiency range
junior = Skill.objects.filter(
    proficiency__gte=30, 
    proficiency__lt=60
)
```

**Admin Features:**
- List view: name, category, proficiency
- Filter: by category, proficiency range
- Search: by name, category
- Custom ordering

---

## Views

### 1. HomeView (TemplateView)

**URL:** `/`
**Template:** `home.html`
**Methods:** GET

**Context Data:**
- `portfolio_info` - PortfolioInfo instance (first entry)
- `featured_projects` - Top 3 featured projects

**Template Variables:**
```django
{{ portfolio_info.name }}
{{ portfolio_info.title }}
{{ portfolio_info.bio }}
{{ portfolio_info.profile_image.url }}
{% for project in featured_projects %}
    {{ project.title }}
{% endfor %}
```

**Example Response:**
```python
{
    'portfolio_info': <PortfolioInfo: John's Portfolio>,
    'featured_projects': [<Project: Project 1>, <Project: Project 2>, <Project: Project 3>]
}
```

---

### 2. AboutView (TemplateView)

**URL:** `/about/`
**Template:** `about.html`
**Methods:** GET

**Context Data:**
- `portfolio_info` - PortfolioInfo instance
- `backend_skills` - Backend skills queryset
- `frontend_skills` - Frontend skills queryset
- `database_skills` - Database skills queryset
- `tools_skills` - Tools skills queryset

**Template Usage:**
```django
{% for skill in backend_skills %}
    <p>{{ skill.name }} - {{ skill.proficiency }}%</p>
{% endfor %}
```

---

### 3. ProjectsView (ListView)

**URL:** `/projects/`
**Template:** `projects.html`
**Methods:** GET
**Pagination:** 9 projects per page

**Context Data:**
- `projects` - Paginated Project queryset
- `portfolio_info` - PortfolioInfo instance
- `page_obj` - Pagination object

**Template Variables:**
```django
{% for project in projects %}
    {{ project.title }}
    {{ project.description }}
    {{ project.github_link }}
    {{ project.live_link }}
{% endfor %}

{% if is_paginated %}
    <!-- Pagination links -->
{% endif %}
```

**Query Parameters:**
- `page=1` - Page number

---

### 4. ResumeView (TemplateView)

**URL:** `/resume/`
**Template:** `resume.html`
**Methods:** GET

**Context Data:**
- `portfolio_info` - PortfolioInfo instance with resume_pdf

**Template Variables:**
```django
{{ portfolio_info.resume_pdf.url }}  <!-- Download link -->
```

---

### 5. ContactView (View)

**URL:** `/contact/`
**Template:** `contact.html`
**Methods:** GET, POST

**GET Request:**
Returns contact form

**POST Request:**
```python
{
    'name': 'John Doe',
    'email': 'john@example.com',
    'message': 'Your message here...'
}
```

**Actions on POST:**
1. Validates form
2. Saves ContactMessage to database
3. Sends email to admin
4. Shows success message
5. Redirects to contact page

**Context Data:**
- `form` - ContactForm instance
- `portfolio_info` - PortfolioInfo instance

**Response:**
- Success: Redirect to `/contact/` with success message
- Error: Re-render form with error messages

**Email:**
- **Subject:** `New Contact Form Submission from {name}`
- **To:** settings.DEFAULT_FROM_EMAIL
- **Body:** Contains name, email, message, timestamp

---

## Forms

### ContactForm

Django ModelForm for ContactMessage.

**Fields:**
- `name` (TextInput)
  - Validation: Minimum 2 characters
  - Placeholder: "Your Name"
  - HTML Class: `form-control`

- `email` (EmailInput)
  - Validation: Valid email format
  - Placeholder: "Your Email"
  - HTML Class: `form-control`

- `message` (Textarea, 5 rows)
  - Validation: Minimum 10 characters
  - Placeholder: "Your Message"
  - HTML Class: `form-control`

**Example Usage:**
```python
from portfolio_app.forms import ContactForm

form = ContactForm({
    'name': 'Jane Doe',
    'email': 'jane@example.com',
    'message': 'I am interested in working with you.'
})

if form.is_valid():
    form.save()
else:
    print(form.errors)
```

---

## URL Routing

### Portfolio App URLs

| URL | View | Name | Methods |
|-----|------|------|---------|
| `/` | HomeView | `home` | GET |
| `/about/` | AboutView | `about` | GET |
| `/projects/` | ProjectsView | `projects` | GET |
| `/resume/` | ResumeView | `resume` | GET |
| `/contact/` | ContactView | `contact` | GET, POST |

### Usage in Templates

```django
<a href="{% url 'home' %}">Home</a>
<a href="{% url 'about' %}">About</a>
<a href="{% url 'projects' %}">Projects</a>
<a href="{% url 'contact' %}">Contact</a>
```

---

## Template Context Processors

Site-wide context variables available in all templates:

- `portfolio_info` - Current PortfolioInfo instance
- Request user information (Django default)
- Messages framework (Django default)

---

## Admin Customization

### ProjectAdmin
- **List Display:** title, created_date, is_featured
- **Search Fields:** title, description, technologies
- **Filter:** created_date, is_featured
- **Read-only:** created_date, updated_date
- **Fieldsets:** Information, Links, Meta

### ContactMessageAdmin
- **List Display:** name, email, created_date, is_read
- **Search Fields:** name, email, message
- **Filter:** created_date, is_read
- **Read-only:** All fields
- **Actions:** Mark as read
- **No Add Permission:** Messages only created via form

### SkillAdmin
- **List Display:** name, category, proficiency
- **Search Fields:** name, category
- **Filter:** category, proficiency

### PortfolioInfoAdmin
- **Fieldsets:** Personal Information, Social Links, Resume, Meta
- **Limit:** One entry only
- **Read-only:** updated_date

---

## QuerySet Methods

### Useful Queries

**Get all featured projects:**
```python
Project.objects.filter(is_featured=True).order_by('-created_date')
```

**Get unread messages:**
```python
ContactMessage.objects.filter(is_read=False).order_by('-created_date')
```

**Get skills by category:**
```python
Skill.objects.filter(category='backend').order_by('-proficiency')
```

**Count projects:**
```python
project_count = Project.objects.count()
featured_count = Project.objects.filter(is_featured=True).count()
```

**Get portfolio info:**
```python
portfolio = PortfolioInfo.objects.first()
# or
portfolio = PortfolioInfo.objects.get(pk=1)
```

---

## Internationalization

All verbose names support Django's translation framework:

```python
from django.utils.translation import gettext_lazy as _

class Project(models.Model):
    title = models.CharField(_("Project Title"), max_length=200)
```

---

## SEO Optimization

### Meta Tags in Templates

```django
<meta name="description" content="Professional Portfolio Website">
<meta name="keywords" content="portfolio, projects, skills, professional">
<meta name="author" content="{{ portfolio_info.name }}">
<meta property="og:title" content="{{ portfolio_info.name }}">
<meta property="og:description" content="{{ portfolio_info.title }}">
```

### Header Structure

1. `<h1>` - Once per page
2. `<h2>` - For major sections
3. `<h3>` - For subsections

### Structured Data (Optional)

Add schema.org markup for rich snippets.

---

## Best Practices

1. **Validation:** Always validate form data
2. **Security:** Use CSRF protection (built-in)
3. **Performance:** Use select_related() for related objects
4. **Caching:** Cache frequently accessed portfolio_info
5. **Backup:** Regular database backups
6. **Logging:** Log errors and important events

---

## Extension Ideas

1. **Blog Section:** Add BlogPost model
2. **Testimonials:** Add Testimonial model
3. **Gallery:** Add image gallery to projects
4. **Search:** Add project search functionality
5. **Tags:** Add tags to projects
6. **Analytics:** Track page views
7. **Comments:** Add comments to projects
8. **Ratings:** Add project ratings

---

For complete examples and usage patterns, see the source code files in the project.
