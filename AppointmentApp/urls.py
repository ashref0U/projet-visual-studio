from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .api_views import SpecialtyViewSet, DoctorViewSet, PatientViewSet, AppointmentViewSet


router = DefaultRouter()
router.register("specialties", SpecialtyViewSet)
router.register("doctors", DoctorViewSet)
router.register("patients", PatientViewSet)
router.register("appointments", AppointmentViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
