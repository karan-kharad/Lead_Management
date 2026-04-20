from django.db import models

# Create your models here.

class Lead(models.Model):
    STATUS_CHOICES = [
        ('new','NEW'),
        ('contacted','Contacted'),
        ('closed','Closed')
    ]

    first_name = models.CharField(max_length=100)
    last_name  = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    company = models.CharField(max_length=100, blank=True)
    source = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name}{self.last_name}"