# Survey-Website

This program uses the Django Framework to support a web app.

The web app currently has a homepage with a survey to fill out job application information. 

To run the Django application, you need to run python manage.py runserver in the terminal to start the application. From there, click the provided link to access your Django website.

Items which are aded to the survey need to be added in views.py, models.py, and forms.py under the Form class. 

For each response, the application sends a confirmation email to the provided email address using gmail. Key and sender address must be provided in the emailing section of settings.py.

The body of the website is in index.html, which is currently configured as a job application website.
