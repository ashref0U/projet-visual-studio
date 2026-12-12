from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Patient


class PatientRegistrationForm(UserCreationForm):
    national_id = forms.CharField(max_length=8)
    phone = forms.CharField(max_length=8)
    birth_date = forms.DateField(required=False)
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=True)
    email = forms.EmailField(required=True)

    class Meta(UserCreationForm.Meta):
        model = Patient
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "national_id",
            "phone",
            "birth_date",
        )


class PatientProfileForm(forms.Form):
    national_id = forms.CharField(
        max_length=8,
        validators=Patient._meta.get_field("national_id").validators,
    )
    phone = forms.CharField(
        max_length=8,
        validators=Patient._meta.get_field("phone").validators,
    )
    birth_date = forms.DateField(
        required=False,
        validators=Patient._meta.get_field("birth_date").validators,
        widget=forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
    )
