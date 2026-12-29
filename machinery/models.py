
from django.db import models
from django.core.exceptions import ValidationError


class MachineryProduct(models.Model):

    category = models.ForeignKey(
        "categories.MachineryCategory",
        on_delete=models.PROTECT,
        related_name="products"
    )

    product_name = models.CharField(max_length=200)
    brand = models.CharField(max_length=150)
    model_number = models.CharField(max_length=150)

    short_description = models.TextField()

    price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        blank=True,
        null=True
    )

    enquiry_only = models.BooleanField(default=False)

    image = models.ImageField(
        upload_to="machinery/",
        blank=True,
        null=True
    )

    is_published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def clean(self):
        if self.price is not None and self.price < 0:
            raise ValidationError({
                "price": "Price cannot be negative."
            })

        if not self.enquiry_only and self.price is None:
            raise ValidationError({
                "price": "Enter a price or select enquiry only."
            })

        if self.enquiry_only and self.price is not None:
            raise ValidationError({
                "price": "Leave price empty for enquiry-only products."
            })

    def __str__(self):
        return f"{self.product_name} - {self.model_number}"

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Machinery Product"
        verbose_name_plural = "Machinery Products"
