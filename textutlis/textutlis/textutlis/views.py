from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return render(request,'index.html')
    #return HttpResponse("hello abhishek") 


def about(request):
    return HttpResponse("about abhishek") 

#def mayfav(request):
    #return HttpResponse('''abhishek <a href="https://www.facebook.com" >my fav1</a><br><a href="https://www.instagram.com" >my fav2</a><br><a href="twitter.com" >my fav3</a><br><a href="https://www.youtube.com''') 

def spaceremover(request):
    return HttpResponse("spaceremover") 


def charcount(request):
    return HttpResponse("charcount") 


def removepunc(request):
    return HttpResponse("removepuc") 


def capitalise(request):
    return HttpResponse("capitalise") 

