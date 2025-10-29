from django.db import models

# Create your models here.
from django.db import models

PLATFORM_CHOICES = [
    ('Bank', 'Bank'),
    ('Instagram', 'Instagram'),
    ('Facebook', 'Facebook'),
    ('PayPal', 'PayPal'),
    ('Other', 'Other'),
]

class FraudReport(models.Model):
    reporter_name = models.CharField(max_length=100, blank=True, null=True)
    account_identifier = models.CharField(max_length=255)  # Could be name, ID, or email
    platform = models.CharField(max_length=50, choices=PLATFORM_CHOICES)
    description = models.TextField()
    evidence = models.FileField(upload_to='evidence/', blank=True, null=True)
    reported_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.account_identifier} reported on {self.reported_at.strftime('%Y-%m-%d')}"