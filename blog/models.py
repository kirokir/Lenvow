from django.db import models
from django.urls import reverse
from django.utils.text import slugify

class BlogPost(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    date = models.DateField()
    featured_image = models.ImageField(upload_to='blog/featured/')
    excerpt = models.TextField()
    body = models.TextField()  # To be rendered as Markdown

    class Meta:
        ordering = ['-date']
        verbose_name = "Blog Post"
        verbose_name_plural = "Blog Posts"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:blog_post_detail', kwargs={'slug': self.slug})