from django.urls import path
from . import views
app_name = "todo_app"
urlpatterns = [
    path("todo/", views.todo, name = "Todo"),
    path("todo/edit/<int:id>", views.todo_edit, name = "edit"),
    path("todo/delete/<int:idDel>", views.todo_delete, name = "delete")
]