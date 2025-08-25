from django.shortcuts import redirect, render

from task.forms import TaskForm
from task.models import Task


def index(request):    
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = TaskForm()
        
    tasks = Task.objects.filter(is_done=False)
    return render(request, 'task/index.html', {
        'tasks':tasks,
        'form': form
    })

    
# path('<int:task_id>/mark_as_done/', views.mark_as_done, name='mark_as_done'),
def mark_as_done(request, task_id):
    task = Task.objects.get(pk=task_id)
    task.is_done = True
    
    task.save()
    return redirect('index')

    
# path('<int:task_id>/delete_task/', views.delete_task, name='delete_task'),
def delete_task(request, task_id):
    task = Task.objects.get(pk=task_id)
    task.delete()
    
    return redirect('index')

  
