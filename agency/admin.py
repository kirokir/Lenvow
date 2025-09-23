from django.contrib import admin
from .models import Testimonial

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    """
    Admin configuration for the Testimonial model.
    """
    list_display = ('author', 'role', 'rating', 'id')
    list_filter = ('rating',)
    search_fields = ('author', 'quote')
    
    fieldsets = (
        (None, {
            'fields': ('author', 'role', 'rating')
        }),
        ('Content', {
            'fields': ('quote', 'image')
        }),
    )