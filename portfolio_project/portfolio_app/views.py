from django.shortcuts import render, redirect
from django.views import View
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.views.generic import TemplateView, ListView
from .models import Project, ContactMessage, Skill, PortfolioInfo
from .forms import ContactForm


class HomeView(TemplateView):
    """Home page view"""
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['portfolio_info'] = PortfolioInfo.objects.first()
        except PortfolioInfo.DoesNotExist:
            context['portfolio_info'] = None
        context['featured_projects'] = Project.objects.filter(is_featured=True)[:3]
        return context


class AboutView(TemplateView):
    """About page view"""
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['portfolio_info'] = PortfolioInfo.objects.first()
        except PortfolioInfo.DoesNotExist:
            context['portfolio_info'] = None
        
        # Group skills by category
        context['backend_skills'] = Skill.objects.filter(category='backend')
        context['frontend_skills'] = Skill.objects.filter(category='frontend')
        context['database_skills'] = Skill.objects.filter(category='database')
        context['tools_skills'] = Skill.objects.filter(category='tools')
        
        return context


class ProjectsView(ListView):
    """Projects list view"""
    model = Project
    template_name = 'projects.html'
    context_object_name = 'projects'
    paginate_by = 9

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['portfolio_info'] = PortfolioInfo.objects.first()
        except PortfolioInfo.DoesNotExist:
            context['portfolio_info'] = None
        return context


class ResumeView(TemplateView):
    """Resume page view"""
    template_name = 'resume.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['portfolio_info'] = PortfolioInfo.objects.first()
        except PortfolioInfo.DoesNotExist:
            context['portfolio_info'] = None
        return context


class ContactView(View):
    """Contact page view"""
    template_name = 'contact.html'

    def get(self, request):
        form = ContactForm()
        try:
            portfolio_info = PortfolioInfo.objects.first()
        except PortfolioInfo.DoesNotExist:
            portfolio_info = None
        return render(request, self.template_name, {
            'form': form,
            'portfolio_info': portfolio_info
        })

    def post(self, request):
        form = ContactForm(request.POST)
        if form.is_valid():
            contact_message = form.save()

            # Send email notification
            try:
                send_contact_email(contact_message)
                messages.success(request, 'Your message has been sent successfully! I will get back to you soon.')
            except Exception as e:
                print(f"Error sending email: {e}")
                messages.warning(request, 'Message received but email notification failed. I will still see your message.')

            return redirect('contact')
        
        try:
            portfolio_info = PortfolioInfo.objects.first()
        except PortfolioInfo.DoesNotExist:
            portfolio_info = None
        
        return render(request, self.template_name, {
            'form': form,
            'portfolio_info': portfolio_info
        })


def send_contact_email(contact_message):
    """Send email notification when contact form is submitted"""
    subject = f"New Contact Form Submission from {contact_message.name}"
    message = f"""
    New message from your portfolio website:
    
    Name: {contact_message.name}
    Email: {contact_message.email}
    
    Message:
    {contact_message.message}
    
    ---
    Sent on: {contact_message.created_date.strftime('%Y-%m-%d %H:%M:%S')}
    """

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [settings.DEFAULT_FROM_EMAIL],
        fail_silently=False,
    )


class NotFoundView(TemplateView):
    """404 error view"""
    template_name = '404.html'
