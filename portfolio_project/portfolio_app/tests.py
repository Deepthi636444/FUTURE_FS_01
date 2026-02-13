from django.test import TestCase, Client
from django.urls import reverse
from .models import Project, ContactMessage, Skill, PortfolioInfo


class ProjectModelTest(TestCase):
    """Test cases for Project model"""
    
    def setUp(self):
        self.project = Project.objects.create(
            title="Test Project",
            description="This is a test project",
            technologies="Python, Django, PostgreSQL",
            github_link="https://github.com/example/project",
            is_featured=True
        )
    
    def test_project_creation(self):
        """Test project creation"""
        self.assertEqual(self.project.title, "Test Project")
        self.assertTrue(self.project.is_featured)
    
    def test_project_string_representation(self):
        """Test project string representation"""
        self.assertEqual(str(self.project), "Test Project")


class ContactMessageModelTest(TestCase):
    """Test cases for ContactMessage model"""
    
    def setUp(self):
        self.message = ContactMessage.objects.create(
            name="John Doe",
            email="john@example.com",
            message="This is a test contact message for testing purposes."
        )
    
    def test_contact_message_creation(self):
        """Test contact message creation"""
        self.assertEqual(self.message.name, "John Doe")
        self.assertEqual(self.message.email, "john@example.com")
        self.assertFalse(self.message.is_read)


class SkillModelTest(TestCase):
    """Test cases for Skill model"""
    
    def setUp(self):
        self.skill = Skill.objects.create(
            name="Django",
            proficiency=90,
            category="backend"
        )
    
    def test_skill_creation(self):
        """Test skill creation"""
        self.assertEqual(self.skill.name, "Django")
        self.assertEqual(self.skill.proficiency, 90)
        self.assertEqual(self.skill.category, "backend")


class ViewTests(TestCase):
    """Test cases for views"""
    
    def setUp(self):
        self.client = Client()
        self.home_url = reverse('home')
        self.about_url = reverse('about')
        self.projects_url = reverse('projects')
        self.contact_url = reverse('contact')
    
    def test_home_view_status_code(self):
        """Test home view returns 200"""
        response = self.client.get(self.home_url)
        self.assertEqual(response.status_code, 200)
    
    def test_about_view_status_code(self):
        """Test about view returns 200"""
        response = self.client.get(self.about_url)
        self.assertEqual(response.status_code, 200)
    
    def test_projects_view_status_code(self):
        """Test projects view returns 200"""
        response = self.client.get(self.projects_url)
        self.assertEqual(response.status_code, 200)
    
    def test_contact_view_get_status_code(self):
        """Test contact view GET returns 200"""
        response = self.client.get(self.contact_url)
        self.assertEqual(response.status_code, 200)
    
    def test_home_view_template(self):
        """Test home view uses correct template"""
        response = self.client.get(self.home_url)
        self.assertTemplateUsed(response, 'home.html')
        self.assertTemplateUsed(response, 'base.html')


class ContactFormTests(TestCase):
    """Test cases for contact form"""
    
    def setUp(self):
        self.contact_url = reverse('contact')
    
    def test_valid_contact_form_submission(self):
        """Test valid contact form submission"""
        data = {
            'name': 'Jane Doe',
            'email': 'jane@example.com',
            'message': 'This is a test message for the contact form.'
        }
        response = self.client.post(self.contact_url, data)
        
        # Check if message was created
        self.assertEqual(ContactMessage.objects.count(), 1)
        message = ContactMessage.objects.first()
        self.assertEqual(message.name, 'Jane Doe')
    
    def test_invalid_contact_form_submission(self):
        """Test invalid contact form submission"""
        data = {
            'name': 'J',  # Too short
            'email': 'invalid-email',  # Invalid email
            'message': 'Short'  # Too short
        }
        response = self.client.post(self.contact_url, data)
        
        # Check if message was NOT created
        self.assertEqual(ContactMessage.objects.count(), 0)
