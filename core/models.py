from django.db import models

# A helper model for Singleton configurations (one-row database tables).
class SingletonModel(models.Model):
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super(SingletonModel, self).save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class SiteConfiguration(SingletonModel):
    # Contact & Social
    whatsapp_number = models.CharField(max_length=20, default="9846547132", help_text="Enter number with country code, e.g., 919846547132")
    phone_number = models.CharField(max_length=20, blank=True, default="+1 (555) 123-0123")
    email = models.EmailField(blank=True, default="hello@photofirm.com")
    address = models.TextField(blank=True, default="123 Creative Avenue\nNew York, NY 10001")
    instagram_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    pinterest_url = models.URLField(blank=True)
    
    # New Footer Content
    footer_tagline = models.CharField(max_length=255, blank=True, default="Capturing life's most beautiful moments with artistry, passion, and precision.")
    hours_text = models.TextField(blank=True, default="Mon-Fri: 9:00 AM - 6:00 PM\nSat: 10:00 AM - 4:00 PM\nSun: By Appointment")

    def __str__(self):
        return "Site Configuration"

class HomePageHero(SingletonModel):
    hero_image = models.ImageField(upload_to='hero/', blank=True, null=True, help_text="Fallback image if no video is provided.")
    hero_video = models.FileField(upload_to='hero/', blank=True, null=True, help_text="Optional. If provided, this will loop in the background instead of the image.")
    headline = models.CharField(max_length=200, default="Capturing Life's Precious Moments")
    subtitle = models.TextField(default="Professional photography and videography services that tell your unique story with artistic excellence and emotional depth.")

    def __str__(self):
        return "Homepage Hero Section"

class AboutPageContent(SingletonModel):
    headline = models.CharField(max_length=200, default="About Lenvow")
    body_text = models.TextField(help_text="The main content for the 'Our Story' section.", default="At Lenvow, we believe every moment has a story worth telling. Our passionate team of photographers and videographers specializes in capturing the essence of your most important occasions with unmatched artistry and professionalism.")
    image = models.ImageField(upload_to='about/', help_text="Image displayed next to the About text.")

    def __str__(self):
        return "About Page Content"

class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    bio = models.TextField()
    photo = models.ImageField(upload_to='team/')
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.name

class FAQItem(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order']
        verbose_name = "FAQ Item"

    def __str__(self):
        return self.question

class Service(models.Model):
    name = models.CharField(max_length=100)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.name

class ContactSubmission(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Submission from {self.full_name}"