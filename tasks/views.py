from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm  # Create a form if needed, or use model forms
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json


def task_list(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks, 'form': form})



@csrf_exempt
def toggle_task(request, task_id):
    task = Task.objects.get(id=task_id)
    task.completed = not task.completed
    task.save()
    return JsonResponse({'success': True})


@csrf_exempt
def delete_task(request, task_id):
    if request.method == 'POST':
        try:
            task = Task.objects.get(id=task_id)
            task.delete()
            return JsonResponse({'success': True, 'message': 'Task deleted successfully.'})
        except Task.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Task not found.'}, status=404)
    return JsonResponse({'success': False, 'message': 'Invalid request method.'}, status=400)