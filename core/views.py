from django.shortcuts import render

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

def textile_machinery(request):
    return render(request, 'core/textile_machinery.html')

def industrial_equipment(request):
    return render(request, 'core/industrial_equipment.html')

def services(request):
    return render(request, 'core/services.html')

def contact(request):
    return render(request, 'core/contact.html')
