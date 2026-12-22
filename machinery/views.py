from django.shortcuts import render
def machinery_list(request):
    return render(request, 'core/textile_machinery.html')
