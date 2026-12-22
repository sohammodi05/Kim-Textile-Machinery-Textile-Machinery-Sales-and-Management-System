from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import EnquiryForm

def enquiry_create(request):
    if request.method == 'POST':
        form = EnquiryForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you. Your enquiry has been submitted successfully.')
            return redirect('enquiry')
    else:
        form = EnquiryForm()
    return render(request, 'enquiries/enquiry_form.html', {'form': form})
