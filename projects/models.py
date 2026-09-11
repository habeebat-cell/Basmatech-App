from django.db import models

class Project(models.Model):
    CATEGORY_CHOICES = [
        ('residential', 'Residential'),
        ('commercial', 'Commercial'),
        ('installation', 'Electrical Installation'),
        ('repairs', 'Electrical Repairs'),
        ('wiring', 'Wiring and Rewiring'),
        ('maintenance', 'Electrical Maintenance'),
    ]

    title = models.CharField(max_length=150)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    image = models.ImageField(upload_to='projects/')
    is_featured = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title