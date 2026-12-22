from django.db import models

class Enquiry(models.Model):
    MACHINERY_CHOICES = [
        ('textile', 'Textile Machinery'),
        ('industrial', 'Industrial Equipment'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    machinery_type = models.CharField(max_length=20, choices=MACHINERY_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_reviewed = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.get_machinery_type_display()}'
