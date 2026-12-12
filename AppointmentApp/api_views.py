from rest_framework import permissions, viewsets

from AccountApp.models import Doctor, Patient, Specialty
from .models import Appointment
from .serializers import (
    AppointmentSerializer,
    DoctorSerializer,
    PatientSerializer,
    SpecialtySerializer,
)


class SpecialtyViewSet(viewsets.ModelViewSet):
    queryset = Specialty.objects.all()
    serializer_class = SpecialtySerializer
    permission_classes = [permissions.IsAuthenticated]


class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]


class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
    permission_classes = [permissions.IsAuthenticated]


class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        if user.is_staff:
            return queryset

        patient = Patient.objects.filter(pk=user.pk).first()
        if patient:
            return queryset.filter(patient=patient)

        doctor = Doctor.objects.filter(pk=user.pk).first()
        if doctor:
            return queryset.filter(doctor=doctor)
        return queryset.none()
