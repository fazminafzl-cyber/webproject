from django.shortcuts import render, redirect
from django.contrib.auth.models import User,auth
from django.contrib import messages
from django.contrib.auth import login


# Create your views here.
def home(request):
    return render(request, "home.html")

def loginpage(request):
    return render(request, "login.html")

def signup(request):
    return render(request, "signup.html")

def about(request):
    return render(request, "about.html")

def base(request):
    return render(request, "base.html")

def usercreate(request):
    if request.method=='POST':
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        username=request.POST['username']
        email=request.POST['email']
        password=request.POST['password']
        cpassword=request.POST['cpassword']

        if password==cpassword:
            if User.objects.filter(username=username).exists():
                messages.info(request,'this username already exists')
                return redirect(signup)
            else:
                user=User.objects.create_user(
                    first_name=first_name,
                    last_name=last_name,
                    username=username,
                    email=email,
                    password=password)
                user.save()
        else:
            messages.info(request,'password doesnot match')
            return redirect(signup)
        return redirect(loginpage)
    # return render(request,'login.html')

def login1(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(request,user)
            messages.info(request,f'welcome {username}')
            return redirect('about')
        else:
             messages.info(request,'invalid username or password')
        return redirect(loginpage)
    return render(request,'login.html')

def logout(request):
    auth.logout(request)
    return redirect('home')









