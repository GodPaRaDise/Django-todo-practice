from django.shortcuts import render
from Todo_app import models
def home(request):
    if request.user.is_authenticated:
        return render(request, "index.html", context={
            "Todo" : models.Todo.objects.filter(author= request.user)
        })
            

    return render(request, "index.html")