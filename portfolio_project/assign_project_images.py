"""Assign created images to projects"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_project.settings')
django.setup()

from portfolio_app.models import Project
from django.core.files import File

projects_data = [
    ('Blog Platform', 'portfolio_app/media/projects/blog_platform.png'),
    ('E-Commerce Store', 'portfolio_app/media/projects/ecommerce_store.png'),
    ('Task Management App', 'portfolio_app/media/projects/task_management.png'),
]

for title, image_path in projects_data:
    project = Project.objects.get(title=title)
    if os.path.exists(image_path):
        with open(image_path, 'rb') as f:
            filename = image_path.split('/')[-1]
            project.image.save(filename, File(f), save=True)
            print(f'✓ Updated: {title} with image')
    else:
        print(f'✗ Image not found: {image_path}')

print("\n✓ All projects updated with images!")
