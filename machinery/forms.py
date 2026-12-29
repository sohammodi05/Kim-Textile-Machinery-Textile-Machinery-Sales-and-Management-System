
from django import forms
from .models import MachineryProduct


class MachineryProductForm(forms.ModelForm):

    class Meta:
        model = MachineryProduct

        fields = [
            "category",
            "product_name",
            "brand",
            "model_number",
            "short_description",
            "price",
            "enquiry_only",
            "image",
            "is_published",
        ]

        widgets = {
            "short_description": forms.Textarea(
                attrs={"rows": 4}
            ),
        }
