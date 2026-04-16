from django.shortcuts import render
def home(request):
    return render(request,"home.html")

def cars(request):
    return render(request,"cars.html")

def contact_us(request):
    return render(request,"contact.html")

def login(request):
    return render(request,"login.html")