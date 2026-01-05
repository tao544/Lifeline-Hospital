from django.shortcuts import render
from django.core.mail import send_mail
from .forms import ContactForm
from .forms import AppointmentForm

def home(request):
    return render(request, "index.html")

def about(request):
    return render(request, "about.html")

def departments(request):
    return render(request, "departments.html")

def services(request):
    return render(request, "services.html")

def doctors(request):
    return render(request, "doctors.html")

def contact(request):
    if request.method =='POST':
        form= ContactForm(request.POST)



        request.POST._mutable=True
        request.POST['message'] =request.POST.get('message')
        if form.is_valid():
            contact= form.save()




            send_mail(
               subject = f"New Contact Form: {contact.subject}",
               message = f"""
            Name: {contact.name}
            Email:{contact.email}
            Message:
            {contact.message}

            """,

                from_email ="Lifeline contact form <no-reply@gmail.com>",
                recipient_list=["adepojutaoheed23@gmail.com", ],
                fail_silently=False
           )


 


    return render(request, "contact.html")

def testimonials(request):
   

    return render(request, "testimonials.html")

def departmentDetails(request):
    return render(request, "department-Details.html")

def privacy(request):
    return render(request, "privacy.html")

def terms(request):
    return render(request, "terms.html")

def appointment(request):
     if request.method =='POST':
        form= AppointmentForm(request.POST)



        request.POST._mutable=True
        request.POST['message'] =request.POST.get('message')
        if form.is_valid():
            contact= form.save()




            send_mail(
               subject = f"New Appointment Form: {contact.subject}",
               message = f"""
            Name: {contact.name}
            Email:{contact.email}
            Message:
            {contact.message}

            """,
                from_email ="Afrilearn contact form <no-reply@gmail.com>",
                recipient_list=["adeedraiment@gmail.com", ],
                fail_silently=False
            )

        message_sent=True
        form =AppointmentForm()   


        return render(request, "appointment.html", {"form": form, "message_sent": message_sent})

def faq(request):
    return render(request, "faq.html")