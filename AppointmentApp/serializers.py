from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from AccountApp.models import Doctor, Patient, Specialty
from .models import Appointment


class SpecialtySerializer(serializers.ModelSerializer):
    class Meta:
        model = Specialty
        fields = "__all__"


class DoctorSerializer(serializers.ModelSerializer):
    specialties = serializers.PrimaryKeyRelatedField(
        queryset=Specialty.objects.all(),
        many=True,
    )

    class Meta:
        model = Doctor
        fields = (
            "id", "username", "first_name", "last_name", "email",
            "license_number", "phone", "specialties",
        )
        read_only_fields = ("id",)


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = (
            "id", "username", "first_name", "last_name", "email",
            "national_id", "phone", "birth_date",
        )
        read_only_fields = ("id",)


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = "__all__"
        read_only_fields = ("created_at", "updated_at")

    def validate(self, attrs):
        appointment = self.instance or Appointment()
        for field, value in attrs.items():
            setattr(appointment, field, value)

        try:
            appointment.clean()
        except DjangoValidationError as exc:
            raise serializers.ValidationError(exc.message_dict)
        return attrs
