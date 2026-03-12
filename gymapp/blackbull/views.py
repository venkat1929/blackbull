from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .models import Member, Attendance

# Create your views here.
def home(request):
    return render(request,'pages/homepage.html')
def membership(request):
    return render(request,'pages/membership.html')
def join(request):
    return render(request, 'pages/join.html')
def attendance(request):
    return render(request, 'pages/attendance.html')
def contact(request):
    return render(request, 'pages/contact.html')
def admin_login(request):

    if request.method == "POST":
        admin_id = request.POST.get("admin_id")
        password = request.POST.get("password")

        if admin_id == "gokul" and password == "venkat1234":
            return redirect("admin_dashboard")
        else:
            return render(request,'pages/admin_login.html',{"error":"Invalid Login"})

    return render(request,'pages/admin_login.html')


# Admin Dashboard
def admin_dashboard(request):
    return render(request,'pages/admin_dasboard.html')

from django.shortcuts import render
from .models import Member

def join(request):

    if request.method == "POST":

        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        plan = request.POST.get("plan")
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")

        Member.objects.create(
            name=name,
            phone=phone,
            email=email,
           
            start_date=start_date,
            end_date=end_date
        )

        return render(request,"pages/join.html",{"success":"Member Added Successfully"})

    return render(request,"pages/join.html")