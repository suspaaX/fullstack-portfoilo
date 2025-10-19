from django.contrib import messages
from django.shortcuts import redirect, render
from app.models import myuser

# Create your views here.
def home(request):
    return render(request, 'home.html' )

def signup(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')

        form =  myuser(request.POST)

        myuser.save()
        

        # myuser = myuser.objects.create_user(username, email ,pass1)
        # myuser.first_name = fname
        # myuser.last_name = lname

        

        messages.sucess(request,'You have sucessfully signup...')

        return redirect('signin')


    return render(request, 'signup.html' )

def signin(request):
    return render(request, 'signin.html' )

def signout(request):
    pass

