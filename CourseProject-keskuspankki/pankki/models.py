from django.db import models
from django.contrib.auth.models import User


class Account(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    iban = models.TextField()
    balance = models.DecimalField(max_digits=10, decimal_places=2)
