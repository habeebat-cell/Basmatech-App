from django.contrib import admin
from .models import SiteSettings, WhyChooseReason, HowItWorksStep, ContactMessage

admin.site.register(SiteSettings)
admin.site.register(WhyChooseReason)
admin.site.register(HowItWorksStep)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'subject', 'email', 'phone_number', 'is_read', 'date_created')
    list_filter = ('is_read', 'date_created')
    search_fields = ('full_name', 'email', 'subject', 'message')
    readonly_fields = ('full_name', 'email', 'phone_number', 'subject', 'message', 'date_created')
    actions = ['mark_as_read', 'mark_as_unread']

    @admin.action(description='Mark selected messages as read')
    def mark_as_read(self, request, queryset):
        queryset.update(is_read=True)

    @admin.action(description='Mark selected messages as unread')
    def mark_as_unread(self, request, queryset):
        queryset.update(is_read=False)