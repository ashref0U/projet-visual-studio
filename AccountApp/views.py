from django.contrib.auth import logout as auth_logout
from django.contrib.auth import login
from django.shortcuts import render, get_object_or_404
from django.shortcuts import redirect
from django.views.decorators.http import require_http_methods
from django.views.generic import ListView

from AccountApp.models import Doctor

from .forms import PatientRegistrationForm
def Doctotr_list(request):
    # Logic to retrieve and display the list of doctors
    list=Doctor.objects.all()
    return render(request, "accountapp/doctor_list.html", {"doctors": list})


class DoctorListView(ListView):
    model = Doctor
    template_name = "accountapp/doctor_list.html"
    context_object_name = "doctors"


def doctor_detail(request, id):
    doctor = get_object_or_404(Doctor, id=id)
    return render(request, "accountapp/doctor_detail.html", {"doctor": doctor})


def patient_list(request):
    
    return render(request, "accountapp/patient_list.html", {"patients": list})  # Replace with actual patient data
    


@require_http_methods(["GET", "POST"])
def logout_view(request):
    if request.method == "POST":
        auth_logout(request)
        return redirect("admin:login")

    return render(request, "accountapp/confirm_logout.html")


def register_patient(request):
    if request.method == "POST":
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            patient = form.save()
            login(request, patient)
            return redirect("appointment_list")
    else:
        form = PatientRegistrationForm()

    return render(request, "accountapp/register.html", {"form": form})
