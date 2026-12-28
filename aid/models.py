from django.db import models
from django.conf import settings

class HelpRequest(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Новий"
        VERIFIED = "verified", "Перевірений"
        ASSIGNED = "assigned", "Призначений"
        IN_TRANSIT = "in_transit", "В дорозі"
        COMPLETED = "completed", "Виконаний"
        CANCELLED = "cancelled", "Скасований"

    title = models.CharField(max_length=255, blank=True)
    applicant = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="help_requests",
    )
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title