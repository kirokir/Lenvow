from django.db import models
from django.urls import reverse
from django.utils.text import slugify

class PortfolioProject(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    date = models.DateField()
    cover_image = models.ImageField(upload_to='portfolio/covers/')
    description = models.TextField()  # To be rendered as Markdown

    class Meta:
        ordering = ['-date']
        verbose_name = "Portfolio Project"
        verbose_name_plural = "Portfolio Projects"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('portfolio:portfolio_detail', kwargs={'slug': self.slug})

class PortfolioImage(models.Model):
    project = models.ForeignKey(PortfolioProject, related_name='gallery_images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='portfolio/gallery/')
    alt_text = models.CharField(max_length=255)

    def __str__(self):
        return f"Image for {self.project.title}"