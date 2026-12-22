from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('textile-machinery/', views.textile_machinery, name='textile_machinery'),
    path('industrial-equipment/', views.industrial_equipment, name='industrial_equipment'),
    path('services/', views.services, name='services'),
    path('contact/', views.contact, name='contact'),
]
