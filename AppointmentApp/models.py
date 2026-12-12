from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.db import models
from django.db.models import UniqueConstraint
from django.utils import timezone

from AccountApp.models import Doctor, Patient


class Appointment(models.Model):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'En attente'
        CONFIRMED = 'CONFIRMED', 'Confirmé'
        CANCELLED = 'CANCELLED', 'Annulé'

    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING,
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctor = models.ForeignKey(
        Doctor,
        related_name='appointments',
        on_delete=models.CASCADE,
    )
    patient = models.ForeignKey(
        Patient,
        related_name='appointments',
        on_delete=models.CASCADE,
    )

    def clean(self):
        super().clean()
        if self.appointment_date is None:
            return

        date_changed = True
        if self.pk:
            previous = type(self).objects.filter(pk=self.pk).values_list(
                'appointment_date',
                flat=True,
            ).first()
            date_changed = previous != self.appointment_date

        if date_changed and self.appointment_date <= timezone.now():
            raise ValidationError({
                'appointment_date': "Appointment date must be later than now.",
            })

    def __str__(self):
        return f"{self.doctor} - {self.appointment_date}"

    class Meta:
        ordering = ['appointment_date']
        constraints = [
            UniqueConstraint(
                fields=['doctor', 'appointment_date'],
                name='unique_doctor_appointment_date',
            ),
        ]