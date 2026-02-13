from django.contrib import admin
from .models import Project, ContactMessage, Skill, PortfolioInfo


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin interface for projects"""
    list_display = ('title', 'created_date', 'is_featured')
    list_filter = ('created_date', 'is_featured')
    search_fields = ('title', 'description', 'technologies')
    readonly_fields = ('created_date', 'updated_date')
    fieldsets = (
        ('Project Information', {
            'fields': ('title', 'description', 'technologies', 'image')
        }),
        ('Links', {
            'fields': ('github_link', 'live_link')
        }),
        ('Meta', {
            'fields': ('is_featured', 'created_date', 'updated_date'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """Admin interface for contact messages"""
    list_display = ('name', 'email', 'created_date', 'is_read')
    list_filter = ('created_date', 'is_read')
    search_fields = ('name', 'email', 'message')
    readonly_fields = ('created_date', 'name', 'email', 'message')
    actions = ['mark_as_read']

    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)
    mark_as_read.short_description = "Mark selected messages as read"

    def has_add_permission(self, request):
        return False


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    """Admin interface for skills"""
    list_display = ('name', 'category', 'proficiency')
    list_filter = ('category', 'proficiency')
    search_fields = ('name', 'category')
    fieldsets = (
        ('Skill Information', {
            'fields': ('name', 'category', 'proficiency')
        }),
    )


@admin.register(PortfolioInfo)
class PortfolioInfoAdmin(admin.ModelAdmin):
    """Admin interface for portfolio information"""
    list_display = ('name', 'title', 'email')
    readonly_fields = ('updated_date',)
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'title', 'bio', 'profile_image', 'email', 'phone', 'location')
        }),
        ('Social Links', {
            'fields': ('linkedin_url', 'github_url', 'twitter_url')
        }),
        ('Resume', {
            'fields': ('resume_pdf',)
        }),
        ('Meta', {
            'fields': ('updated_date',),
            'classes': ('collapse',)
        }),
    )

    def has_add_permission(self, request):
        # Only allow one portfolio info entry
        return not PortfolioInfo.objects.exists()
