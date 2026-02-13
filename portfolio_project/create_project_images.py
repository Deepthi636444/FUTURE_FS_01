"""Create placeholder project images"""
import os
from PIL import Image, ImageDraw, ImageFont
import io

# Create media/projects directory if it doesn't exist
media_dir = 'portfolio_app/media/projects'
os.makedirs(media_dir, exist_ok=True)

# Project data with colors
projects = [
    {
        'title': 'Blog Platform',
        'filename': 'blog_platform.png',
        'color': '#0d6efd',  # Primary blue
        'icon': '📝'
    },
    {
        'title': 'E-Commerce Store',
        'filename': 'ecommerce_store.png',
        'color': '#198754',  # Success green
        'icon': '🛒'
    },
    {
        'title': 'Task Management App',
        'filename': 'task_management.png',
        'color': '#0dcaf0',  # Info cyan
        'icon': '✓'
    }
]

def hex_to_rgb(hex_color):
    """Convert hex color to RGB tuple"""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

def create_project_image(title, color, icon, filename):
    """Create a placeholder image for a project"""
    # Create image with gradient-like background
    img = Image.new('RGB', (800, 500), color=hex_to_rgb(color))
    draw = ImageDraw.Draw(img)
    
    # Add some visual interest with rectangles
    overlay = Image.new('RGBA', img.size, (255, 255, 255, 0))
    overlay_draw = ImageDraw.Draw(overlay)
    
    # Add semi-transparent shapes for visual interest
    overlay_draw.rectangle([0, 0, 200, 500], fill=(255, 255, 255, 10))
    overlay_draw.rectangle([600, 0, 800, 500], fill=(255, 255, 255, 10))
    overlay_draw.rectangle([0, 350, 800, 500], fill=(0, 0, 0, 15))
    
    # Convert overlay to RGB and paste
    background = Image.new('RGB', img.size, hex_to_rgb(color))
    background.paste(Image.alpha_composite(img.convert('RGBA'), overlay), (0, 0))
    img = background
    draw = ImageDraw.Draw(img)
    
    # Add emoji icon (using basic text)
    try:
        # Try to use a larger font
        font_size = 120
        font = ImageFont.load_default()
    except:
        font = ImageFont.load_default()
    
    # Draw icon in center (approximate positioning)
    text_bbox = draw.textbbox((0, 0), icon, font=font)
    icon_width = text_bbox[2] - text_bbox[0]
    icon_height = text_bbox[3] - text_bbox[1]
    icon_x = (800 - icon_width) // 2
    icon_y = 150
    draw.text((icon_x, icon_y), icon, fill=(255, 255, 255, 255), font=font)
    
    # Draw title text
    try:
        title_font_size = 48
        title_font = ImageFont.load_default()
    except:
        title_font = ImageFont.load_default()
    
    title_bbox = draw.textbbox((0, 0), title, font=title_font)
    title_width = title_bbox[2] - title_bbox[0]
    title_x = (800 - title_width) // 2
    title_y = 300
    draw.text((title_x, title_y), title, fill=(255, 255, 255), font=title_font)
    
    # Save image
    filepath = os.path.join(media_dir, filename)
    img.save(filepath, 'PNG')
    print(f"✓ Created: {filename}")
    return filepath

# Create all project images
for project in projects:
    create_project_image(
        project['title'],
        project['color'],
        project['icon'],
        project['filename']
    )

print(f"\n✓ All project images created in {media_dir}/")
print("Next: Run 'python manage.py shell' and execute:")
print("""
from portfolio_app.models import Project
from django.core.files import File

projects_data = [
    ('Blog Platform', 'portfolio_app/media/projects/blog_platform.png'),
    ('E-Commerce Store', 'portfolio_app/media/projects/ecommerce_store.png'),
    ('Task Management App', 'portfolio_app/media/projects/task_management.png'),
]

for title, image_path in projects_data:
    project = Project.objects.get(title=title)
    with open(image_path, 'rb') as f:
        project.image.save(image_path.split('/')[-1], File(f))
    print(f'Updated: {title}')
""")
