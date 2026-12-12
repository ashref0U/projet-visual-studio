from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from AccountApp.forms import PatientProfileForm
from AccountApp.models import Doctor, Patient
from .models import Appointment
from .forms import AppointmentForm


@login_required
def appointment_list(request):
    patient = Patient.objects.filter(pk=request.user.pk).first()
    doctor = Doctor.objects.filter(pk=request.user.pk).first()

    if patient:
        appointments = Appointment.objects.filter(patient=patient)
    elif doctor:
        appointments = Appointment.objects.filter(doctor=doctor)
    else:
        appointments = Appointment.objects.all() if request.user.is_staff else Appointment.objects.none()

    date_filter = request.GET.get("filter", "all")
    today = timezone.localdate()

    if date_filter == "today":
        appointments = appointments.filter(appointment_date__date=today)
        card_title = "Today's appointments"
    elif date_filter == "past":
        appointments = appointments.filter(appointment_date__date__lt=today)
        card_title = "Past appointments"
    else:
        date_filter = "all"
        card_title = "All appointments"

    return render(
        request,
        "appointmentapp/appointment_list.html",
        {
            "appointments": appointments,
            "active_filter": date_filter,
            "card_title": card_title,
        },
    )


@login_required
def appointment_create(request):
    patient = Patient.objects.filter(pk=request.user.pk).first()
    if patient is None:
        if request.method == "POST":
            profile_form = PatientProfileForm(request.POST)
            if profile_form.is_valid():
                patient = Patient(
                    user_ptr=request.user,
                    **profile_form.cleaned_data,
                )
                # Preserve inherited User columns when inserting the child row.
                for field in request.user._meta.concrete_fields:
                    if not field.primary_key:
                        setattr(
                            patient,
                            field.attname,
                            getattr(request.user, field.attname),
                        )
                patient.save()
                return redirect("appointment_create")
        else:
            profile_form = PatientProfileForm()

        return render(
            request,
            "appointmentapp/patient_profile_form.html",
            {"form": profile_form},
        )

    if request.method == "POST":
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.save()
            return redirect("appointment_list")
    else:
        form = AppointmentForm()

    return render(
        request,
        "appointmentapp/appointment_form.html",
        {"form": form},
    )
