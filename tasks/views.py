from django.shortcuts import render,get_object_or_404,redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Task

@login_required
def task_list(request):
    if request.method == "POST":
        title = request.POST.get("title","").strip()
        if title:
            Task.objects.create(title=title,user=request.user)
        return redirect("task_list")
    tasks = Task.objects.filter(user=request.user).order_by("-created")
    return render(request,"list.html", {"tasks": tasks})    

@login_required        
def toggle_task(request,task_id):
    if request.method == "POST":
        task = get_object_or_404(Task,id=task_id,user=request.user)
        task.done = not task.done
        task.save()
    return redirect("task_list")

@login_required
def delete_task(request,task_id):
    if request.method == "POST":
        task = get_object_or_404(Task,id=task_id,user=request.user)
        task.delete()
    return redirect("task_list")


@login_required
def edit_task(request,task_id):
    task = get_object_or_404(Task, id=task_id,user=request.user)
    if request.method == "POST":
            title = request.POST.get("title","").strip()
            if title:
                task.title = title
                task.save()
                return redirect("task_list")
    return render(request,"edit.html",{"task":task})


def signup(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("task_list")
    return render(request,"registration/signup.html",{"form":form})
