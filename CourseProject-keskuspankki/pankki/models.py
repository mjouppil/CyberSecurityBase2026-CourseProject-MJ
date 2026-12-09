from django.db import models
from django.contrib.auth.models import User


class PaymentReferenceNumber(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    reference_number = models.TextField()
