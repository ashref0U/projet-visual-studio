from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone


phone_validator = RegexValidator(
    r'^\d{8}$',
    message="Phone number must contain exactly 8 digits.",
)
national_id_validator = RegexValidator(
    r'^\d{8}$',
    message="National ID must contain exactly 8 digits.",
)


def validate_past_date(value):
    if value >= timezone.localdate():
        raise ValidationError("Birth date must be earlier than today's date.")


class User(AbstractUser):
    pass


class Specialty(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        ordering = ['name']


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    phone = models.CharField(
        max_length=8,
        blank=True,
        validators=[phone_validator],
    )
    specialties = models.ManyToManyField(Specialty, related_name='doctors')

    def __str__(self):
        return self.username


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[national_id_validator],
    )
    phone = models.CharField(
        max_length=8,
        blank=True,
        validators=[phone_validator],
    )
    birth_date = models.DateField(
        blank=True,
        null=True,
        validators=[validate_past_date],
    )

    def __str__(self):
        return self.username