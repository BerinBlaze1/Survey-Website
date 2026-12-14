######################################################################################################
# IMPORTS
######################################################################################################


from django.shortcuts import render
from .forms import ContactForm
from .models import Form
from django.contrib import messages
from django.core.mail import EmailMessage


######################################################################################################
# FUNCTIONS
######################################################################################################


#Define the application form
def index(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            #Fill out data in form with user provided data
            first_name = form.cleaned_data["first_name"]
            last_name = form.cleaned_data["last_name"]
            email = form.cleaned_data["email"]
            date = form.cleaned_data["date"]
            occupation = form.cleaned_data["occupation"]

        # Instantiate form object with user data
        Form.objects.create(first_name=first_name, last_name=last_name,
                            email=email, date=date, occupation=occupation)

        #Define confirmation message body
        message_body = f"A new job application was submitted. Thank you {first_name}"
        subject = "Form submission confirmation"

        #Create emaiil message instance
        email_message = EmailMessage(subject, message_body, to=[email])
        #Send email message using email host specified in settings.py
        email_message.send()

        #Print on screen confirmation to user
        messages.success(request, "Information submitted successfully! "
                                  "\n Thank you!")
    return render(request, "index.html")