from django.db import models


class SiteSettings(models.Model):
    hero_image = models.ImageField(upload_to='site/')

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