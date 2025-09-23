from django.contrib import admin
from .models import (
    SiteConfiguration, HomePageHero, AboutPageContent,
    TeamMember, FAQItem, Service, ContactSubmission
)

@admin.register(SiteConfiguration)
class SiteConfigurationAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Contact Information', {
            'fields': ('phone_number', 'email', 'address', 'whatsapp_number')
        }),
        ('Footer Content', {
            'fields': ('footer_tagline', 'hours_text')
        }),
        ('Social Media URLs', {
            'classes': ('collapse',),
            'fields': ('instagram_url', 'facebook_url', 'linkedin_url', 'youtube_url', 'pinterest_url')
        }),
    )
    def has_add_permission(self, request):
        return SiteConfiguration.objects.count() == 0
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(HomePageHero)
class HomePageHeroAdmin(admin.ModelAdmin):
    fieldsets = (
        (None, {
            'fields': ('headline', 'subtitle')
        }),
        ('Background Media (Video takes priority)', {
            'fields': ('hero_video', 'hero_image')
        }),
    )
    def has_add_permission(self, request):
        return HomePageHero.objects.count() == 0
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(AboutPageContent)
class AboutPageContentAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return AboutPageContent.objects.count() == 0
    def has_delete_permission(self, request, obj=None):
        return False

@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'display_order')
    list_editable = ('display_order',)

@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ('question', 'display_order')
    list_editable = ('display_order',)

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order')
    list_editable = ('display_order',)

@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'submitted_at')
    readonly_fields = ('full_name', 'email', 'message', 'submitted_at')
    def has_add_permission(self, request):
        return False