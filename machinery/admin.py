
from django.contrib import admin
from .models import MachineryProduct


@admin.register(MachineryProduct)
class MachineryProductAdmin(admin.ModelAdmin):
    list_display = (
        "product_name",
        "category",
        "brand",
        "model_number",
        "price",
        "enquiry_only",
        "is_published",
    )

    list_filter = (
        "category",
        "brand",
        "enquiry_only",
        "is_published",
    )

    search_fields = (
        "product_name",
        "brand",
        "model_number",
    )

    list_editable = ("is_published",)
    readonly_fields = ("created_at", "updated_at")
