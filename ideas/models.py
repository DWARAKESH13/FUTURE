from django.db import models
from django.conf import settings

class Category(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

def create_default_categories():
    categories = ["ARTIFICIAL INTELLIGENCE", "CLOUD COMPUTING", "DATA SCIENCE", "CYBER SECURITY", "INTERNET OF THINGS", "SOFTWARE DEVELOPMENT", "BLOCKCHAIN"]
    for category in categories:
        Category.objects.get_or_create(name=category)

class ProjectIdea(models.Model):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
    ]
    title = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    basic_description = models.CharField(max_length=255)
    detailed_description = models.TextField()
    attachments = models.FileField(upload_to='attachments/', blank=True, null=True)
    project_links = models.URLField(blank=True, null=True)
    future_scope = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    def __str__(self):
        return self.title
