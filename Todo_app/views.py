from django.shortcuts import render, redirect
from .models import Todo
# Create your views here.
def todo(request):

    if request.method == "POST" and request.user.is_authenticated:
        title = request.POST.get("title")
        description = request.POST.get("description")
        status = request.POST.get("status") == "on"
        
        if title and description :
            Todo.objects.create(author = request.user ,title = title, descriptions = description, status = status)
            return redirect("index")

    return render(request, "Todo_app/todo.html")

def todo_edit(request, id):
    if request.user.is_authenticated and request.method == "POST":
        title_edit = request.POST.get("title_edit")
        description_edit = request.POST.get("description_edit")
        status_edit = request.POST.get("status_edit") == "on"
        edit_model = Todo.objects.get(id = id)
        
        if title_edit :
            edit_model.title = title_edit
            
        if description_edit:
            edit_model.descriptions = description_edit

        edit_model.status = status_edit
        edit_model.save()
        return redirect("index")
        
    return render(request, "Todo_app/editTodo.html")

def todo_delete(request, idDel):
    if request.user.is_authenticated:
        delet = Todo.objects.filter(id = idDel)
        delet.delete()
        return redirect("index")

    return redirect("index")
    