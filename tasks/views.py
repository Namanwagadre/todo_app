from django.shortcuts import render,get_object_or_404,redirect
from .models import Task

def task_list(request):
    if request.method == "POST":
        title = request.POST.get("title","").strip()
        if title:
            Task.objects.create(title=title)
        return redirect("task_list")
    tasks = Task.objects.order_by("-created")
    return render(request,"list.html", {"tasks": tasks})    
        
def toggle_task(request,task_id):
    if request.method == "POST":
        task = get_object_or_404(Task,id=task_id)
        task.done = not task.done
        task.save()
    return redirect("task_list")


def delete_task(request,task_id):
    if request.method == "POST":
        task = get_object_or_404(Task,id=task_id)
        task.delete()
    return redirect("task_list")


def edit_task(request,task_id):
    task = get_object_or_404(Task, id=task_id)
    if request.method == "POST":
            title = request.POST.get("title","").strip()
            if title:
                task.title = title
                task.save()
                return redirect("task_list")
    return render(request,"edit.html",{"task":task})