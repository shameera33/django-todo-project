
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Task
from .forms import TaskForm


def home(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            Task.objects.create(
                title=form.cleaned_data['title'],
                description=form.cleaned_data['description'],
                priority=form.cleaned_data['priority'].capitalize(),
                due_date=form.cleaned_data['due_date']
            )

            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'tasks/home.html', {'form': form})


def task_list(request):
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task.title = form.cleaned_data['title']
            task.description = form.cleaned_data['description']
            task.priority = form.cleaned_data['priority'].capitalize()
            task.due_date = form.cleaned_data['due_date']

            task.save()

            return redirect('task_list')

    else:
        form = TaskForm(initial={
            'title': task.title,
            'description': task.description,
            'priority': task.priority,
            'due_date': task.due_date,
        })

    return render(request, 'tasks/edit_task.html', {
        'form': form,
        'task': task
    })


@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.is_completed = not task.is_completed
    task.save()

    return redirect('task_list')


@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()

    return redirect('task_list')
