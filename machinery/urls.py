from django.urls import path
from . import views
urlpatterns = [path('', views.machinery_list, name='machinery_list')]
