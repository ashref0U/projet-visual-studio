from django.urls import path
from django.views.generic import detail

from AccountApp.models import Doctor

from .views import Doctotr_list, DoctorListView, doctor_detail


app_name = "AccountApp"

urlpatterns = [
    path('doctors/', Doctotr_list, name='doctor_list'),
    path('ListtView/<int:id>/', DoctorListView.as_view(), name='doctor_list_view'),
    path('detail/<int:id>/', doctor_detail, name='doctor_detail'),
    path('detail/<int:id>/', detail.DetailView.as_view(model=Doctor), name='doctor_detail'),
]

