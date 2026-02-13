from django.db import models
from django.core.validators import URLValidator
from django.utils import timezone

class Project(models.Model):
    """Model for portfolio projects"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    technologies = models.CharField(max_length=300, help_text="Comma-separated technologies used")
    github_link = models.URLField(validators=[URLValidator()], blank=True, null=True)
    live_link = models.URLField(validators=[URLValidator()], blank=True, null=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_date']
        verbose_name_plural = "Projects"

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Model for contact form messages"""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_date']
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"Message from {self.name} - {self.created_date.strftime('%Y-%m-%d %H:%M')}"


class Skill(models.Model):
    """Model for skills with proficiency levels"""
    name = models.CharField(max_length=100)
    proficiency = models.IntegerField(default=50, help_text="Proficiency level 0-100")
    category = models.CharField(max_length=50, choices=[
        ('backend', 'Backend'),
        ('frontend', 'Frontend'),
        ('tools', 'Tools & Technologies'),
        ('database', 'Database'),
    ], default='tools')

    class Meta:
        ordering = ('category', '-proficiency')

    def __str__(self):
        return self.name


class PortfolioInfo(models.Model):
    """Model for general portfolio information"""
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=150)
    bio = models.TextField()
    profile_image = models.ImageField(upload_to='profile/', blank=True, null=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    linkedin_url = models.URLField(blank=True, null=True)
    github_url = models.URLField(blank=True, null=True)
    twitter_url = models.URLField(blank=True, null=True)
    resume_pdf = models.FileField(upload_to='resume/', blank=True, null=True)
    updated_date = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Portfolio Info"

    def __str__(self):
        return f"{self.name}'s Portfolio"
