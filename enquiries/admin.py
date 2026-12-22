from django.contrib import admin
from .models import Enquiry

@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'machinery_type', 'created_at', 'is_reviewed')
    list_filter = ('machinery_type', 'is_reviewed', 'created_at')
    search_fields = ('name', 'email', 'phone')
    readonly_fields = ('created_at',)
