from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .models import Service, Doctor, Testimonial
from .forms import ContactForm

def home(request):
    services = Service.objects.all()[:6]
    doctors = Doctor.objects.all()[:4]
    testimonials = Testimonial.objects.all()[:3]
    form = ContactForm()
    return render(request, 'core/index.html', {
        'services': services,
        'doctors': doctors,
        'testimonials': testimonials,
        'form': form
    })

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            cd = form.cleaned_data
            send_mail(
                f"Mesaj de pe site de la {cd['name']}",
                f"{cd['message']}\n\nTelefon: {cd.get('phone')}\nEmail: {cd['email']}",
                settings.DEFAULT_FROM_EMAIL,
                [settings.CONTACT_EMAIL],
            )
            return redirect('home')
    return redirect('home')
