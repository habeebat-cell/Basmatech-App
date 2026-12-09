from django.db import models


class SiteSettings(models.Model):
    hero_image = models.ImageField(upload_to='site/')
    services_section_image = models.ImageField(upload_to='site/', blank=True, null=True)

    # Contact info (used in Contact page and footer)
    phone_number = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    whatsapp_link = models.URLField(blank=True)
    business_hours = models.CharField(max_length=100, blank=True)
    service_areas = models.CharField(max_length=255, blank=True)

    # About page content
    about_bio = models.TextField(blank=True)
    mission_statement = models.TextField(blank=True)
    vision_statement = models.TextField(blank=True)

    # Footer
    footer_tagline = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return "Site Settings"


class WhyChooseReason(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=255)
    icon = models.ImageField(upload_to='reason_icons/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class HowItWorksStep(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=20)
    subject = models.CharField(max_length=150)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_created']

    def __str__(self):
        return f"{self.full_name}: {self.subject}"