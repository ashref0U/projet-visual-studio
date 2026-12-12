from django.contrib.auth import SESSION_KEY, get_user_model
from django.core.management import call_command
from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from .models import Doctor, Patient, Specialty


class LogoutViewTests(TestCase):
    def test_get_displays_logout_confirmation(self):
        response = self.client.get("/Quit/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="csrfmiddlewaretoken"')

    def test_post_logs_out_and_redirects_to_admin_login(self):
        user = get_user_model().objects.create_user(
            username="logout-test",
            password="test-password",
        )
        self.client.force_login(user)

        response = self.client.post("/Quit/")

        self.assertRedirects(response, "/admin/login/")
        self.assertNotIn(SESSION_KEY, self.client.session)


class PatientModelTests(TestCase):
    def test_birth_date_must_be_in_the_past(self):
        patient = Patient(
            username="patient-test",
            national_id="12345678",
            phone="12345678",
            birth_date=timezone.localdate(),
        )

        with self.assertRaises(ValidationError):
            patient.full_clean()


class PatientRegistrationTests(TestCase):
    def test_register_patient_and_redirect_to_appointments(self):
        response = self.client.post("/register/", {
            "username": "new-patient",
            "password1": "StrongPassword123!",
            "password2": "StrongPassword123!",
            "first_name": "Ali",
            "last_name": "Ben Salah",
            "email": "ali@example.com",
            "national_id": "87654321",
            "phone": "98765432",
            "birth_date": "2000-01-01",
        })

        self.assertRedirects(response, "/appointments/")
        self.assertTrue(Patient.objects.filter(username="new-patient").exists())


class DemoDoctorCommandTests(TestCase):
    def test_seed_command_is_repeatable(self):
        call_command("seed_demo_doctors", verbosity=0)
        call_command("seed_demo_doctors", verbosity=0)

        self.assertEqual(Doctor.objects.count(), 3)
        self.assertEqual(Specialty.objects.count(), 3)
