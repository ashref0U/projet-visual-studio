"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import include, path
from django.conf import settings
from django.conf.urls.static import static
from AccountApp.views import logout_view
from django.contrib.auth.views import LoginView
from AccountApp import views as account_views
from AppointmentApp import views as appointment_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', appointment_views.appointment_list, name='home'),
    path('login/', LoginView.as_view(template_name='accountapp/login.html'), name='login'),
    path('register/', account_views.register_patient, name='register'),
    path('Quit/', logout_view, name='logout'),
    path('appointments/', appointment_views.appointment_list, name='appointment_list'),
    path('appointments/new/', appointment_views.appointment_create, name='appointment_create'),
    path('api/', include('AppointmentApp.api_urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
