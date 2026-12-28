from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    class Role(models.TextChoices):
        APPLICANT = "applicant", "Заявник"
        COORDINATOR = "coordinator", "Координатор"
        STOREKEEPER = "storekeeper", "Комірник"
        DRIVER = "driver", "Водій"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.APPLICANT)
    phone = models.CharField(max_length=20, blank=True)