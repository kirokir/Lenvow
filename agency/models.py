from django.db import models

class Testimonial(models.Model):
    """
    Represents a client testimonial displayed on the homepage.
    """
    quote = models.TextField()
    author = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True, help_text="e.g., Bride, Corporate Client")
    rating = models.PositiveIntegerField(
        default=5,
        help_text="A star rating from 1 to 5."
    )
    image = models.ImageField(
        upload_to='testimonials/',
        help_text="Upload a circular or square image of the author."
    )

    class Meta:
        ordering = ['-id'] # Shows the most recently added testimonials first.
        verbose_name = "Testimonial"
        verbose_name_plural = "Testimonials"

    def __str__(self):
        return f'Testimonial by {self.author}'