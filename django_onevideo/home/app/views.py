from django.shortcuts import redirect, render
from django.http import HttpResponse
from app.models import Contact
from datetime import datetime


# Create your views here.

def index(request):

        
    return render(request,'index.html',{})


def about(request):
    return render(request,'about.html',{})


def services(request):
    return render(request,'services.html',{})


def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc')

        contact = Contact(name=name,email=email,phone=phone,desc=desc,date=datetime.today())

        contact.save()

        

        
#       {% if messages %}
#         <ul class="messages">
#     {% for message in messages %}
#     <li{% if message.tags %} class="{{ message.tags }}"{% endif %}>{{ message }}</li>
#     {% endfor %}
# </ul>
# {% endif %}




    return render(request,'contact.html')

