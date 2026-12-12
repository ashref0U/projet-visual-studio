from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from AccountApp.models import Doctor, Patient, User
from .models import Appointment


class AppointmentModelTests(TestCase):
    def setUp(self):
        self.doctor = Doctor.objects.create_user(
            username="doctor-test",
            license_number="123456",
            phone="12345678",
        )
        self.patient = Patient.objects.create_user(
            username="patient-test",
            national_id="12345678",
            phone="12345678",
        )

    def test_new_appointment_must_be_in_the_future(self):
        appointment = Appointment(
            doctor=self.doctor,
            patient=self.patient,
            reason="Consultation",
            appointment_date=timezone.now() - timedelta(days=1),
        )

        with self.assertRaises(ValidationError):
            appointment.full_clean()

    def test_past_appointment_can_be_modified(self):
        appointment = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            reason="Consultation",
            appointment_date=timezone.now() - timedelta(days=1),
        )
        appointment.status = Appointment.Status.CONFIRMED
        appointment.full_clean()


class FrontAndApiTests(TestCase):
    def setUp(self):
        self.patient = Patient.objects.create_user(
            username="api-patient",
            password="StrongPassword123!",
            national_id="11223344",
            phone="11223344",
        )
        self.doctor = Doctor.objects.create_user(
            username="filter-doctor",
            license_number="F12345",
            phone="55667788",
        )

    def test_appointment_list_filters_today_and_past(self):
        now = timezone.now()
        Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            reason="Past visit",
            appointment_date=now - timedelta(days=2),
        )
        Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            reason="Today's visit",
            appointment_date=now,
        )
        self.client.force_login(self.patient)

        today_response = self.client.get("/appointments/", {"filter": "today"})
        past_response = self.client.get("/appointments/", {"filter": "past"})

        self.assertContains(today_response, "Today&#x27;s visit")
        self.assertNotContains(today_response, "Past visit")
        self.assertContains(past_response, "Past visit")
        self.assertNotContains(past_response, "Today&#x27;s visit")

    def test_appointments_page_requires_login(self):
        response = self.client.get("/appointments/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login/", response.url)

    def test_api_requires_authentication(self):
        response = self.client.get("/api/appointments/")
        self.assertEqual(response.status_code, 403)

    def test_patient_can_list_appointments_through_api(self):
        self.client.force_login(self.patient)
        response = self.client.get("/api/appointments/")
        self.assertEqual(response.status_code, 200)

    def test_existing_user_can_complete_patient_profile_before_booking(self):
        user = User.objects.create_user(
            username="regular-user",
            password="StrongPassword123!",
        )
        Doctor.objects.create_user(
            username="booking-doctor",
            license_number="D12345",
            phone="12345678",
        )
        self.client.force_login(user)

        profile_response = self.client.get("/appointments/new/")
        self.assertContains(profile_response, 'type="date"')

        response = self.client.post(
            "/appointments/new/",
            {
                "national_id": "22334455",
                "phone": "22334455",
                "birth_date": "2000-01-01",
            },
            follow=True,
        )

        self.assertEqual(response.status_code, 200, response.redirect_chain)
        self.assertTrue(Patient.objects.filter(pk=user.pk).exists())
        user.refresh_from_db()
        self.assertTrue(user.check_password("StrongPassword123!"))
        self.assertContains(response, "booking-doctor")
