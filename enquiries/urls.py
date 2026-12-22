from django.urls import path
from . import views

urlpatterns = [
    path('', views.enquiry_create, name='enquiry'),
]
