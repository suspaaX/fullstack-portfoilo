from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def index(request):
    return render(request,'index.html' )

def add_emp(request):
    if request.method == 'POST':
        fname.POST = ['first_name']
        lname.POST = ['last_name']
        

        add_emp = Add(fname=first_name,lname=last_name)
        add_emp.save()





    return render(request,'add_emp.html' )

def list_emp(request):
    return render(request,'list_emp.html' )

def remove_emp(request):
    return render(request,'remove_emp.html' )

def filter_emp(request):
    return render(request,'filter_emp.html' )