from django.shortcuts import render, redirect
from django. contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User

# Create your views here.
def loginUser(request):

    if request.user.is_authenticated:
        return redirect("index")

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if username and password:
            user = authenticate(request,username = username, password = password)

            if user is not None:
                login(request, user)
                return redirect("index")
            else:
                messages.error(request, "User name or Password Wrong")
        else:
            messages.error(request, "username and password not empty")

    return render(request, "accounts_app\login.html")

def registerUser(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")
        

        if not username or not password1 or not password2:
            messages.error(request, "Name or Password Empty")
        elif password1 != password2:
            messages.error(request, "Password not equality")
        elif User.objects.filter(username=username).exists():
            messages.error(request, "There is a nickname")

        else:
            user = User.objects.create_user(
                username = username, password = password1
            )
            login(request, user)
            return redirect("index")

    return render(request, "accounts_app/register.html")

def logoutUser(request):
    if request.user.is_authenticated:
        logout(request)

    
    return redirect("index")