from django.core.management.base import BaseCommand
from django.db import transaction

from AccountApp.models import Doctor, Specialty


DEMO_DOCTORS = (
    {
        "username": "demo_cardiology",
        "first_name": "Demo",
        "last_name": "Cardiologie",
        "license_number": "D00001",
        "phone": "90000001",
        "specialty": "Cardiologie",
    },
    {
        "username": "demo_dermatology",
        "first_name": "Demo",
        "last_name": "Dermatologie",
        "license_number": "D00002",
        "phone": "90000002",
        "specialty": "Dermatologie",
    },
    {
        "username": "demo_pediatrics",
        "first_name": "Demo",
        "last_name": "Pediatrie",
        "license_number": "D00003",
        "phone": "90000003",
        "specialty": "Pédiatrie",
    },
)


class Command(BaseCommand):
    help = "Create fictitious doctors and specialties for local testing."

    @transaction.atomic
    def handle(self, *args, **options):
        for doctor_data in DEMO_DOCTORS:
            data = doctor_data.copy()
            specialty_name = data.pop("specialty")
            doctor, created = Doctor.objects.get_or_create(
                username=data["username"],
                defaults=data,
            )
            if created:
                doctor.set_unusable_password()
                doctor.save(update_fields=["password"])

            specialty, _ = Specialty.objects.get_or_create(name=specialty_name)
            doctor.specialties.add(specialty)
            self.stdout.write(f"{'Created' if created else 'Kept'} {doctor}")

        self.stdout.write(self.style.SUCCESS("Demo doctors are ready."))
