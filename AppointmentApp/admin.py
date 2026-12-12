from django.contrib import admin
from django.contrib.admin import SimpleListFilter
from django.utils import timezone

from .models import Appointment


class AppointmentDateFilter(SimpleListFilter):
    title = "appointment date"
    parameter_name = "appointment_period"

    def lookups(self, request, model_admin):
        return (
            ("today", "Today"),
            ("past", "Past"),
        )

    def queryset(self, request, queryset):
        today = timezone.localdate()
        if self.value() == "today":
            return queryset.filter(appointment_date__date=today)
        if self.value() == "past":
            return queryset.filter(appointment_date__date__lt=today)
        return queryset


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'doctor',
        'patient',
        'appointment_date',
        'status',
        'duration_minutes',
    )
    list_filter = ('status', 'doctor', AppointmentDateFilter)
    search_fields = (
        'doctor__username',
        'patient__username',
        'reason',
    )
    ordering = ('appointment_date',)
