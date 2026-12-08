from django.contrib import messages
from .forms import TaskForm
from datetime import datetime

from django.shortcuts import render, redirect


def home(request):
    return render(request, 'tasks/home.html')


def html_task_form(request):
    errors = {}

    form_data = {
        'title': '',
        'description': '',
        'priority': '',
        'due_date': '',
    }

    if request.method == 'POST':

        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        priority = request.POST.get('priority', '')
        due_date = request.POST.get('due_date', '')

        form_data = {
            'title': title,
            'description': description,
            'priority': priority,
            'due_date': due_date,
        }

        # Validate title
        if not title:
            errors['title'] = 'Task title is required.'
        elif len(title) < 3:
            errors['title'] = 'Task title must contain at least 3 characters.'

        # Validate description
        if not description:
            errors['description'] = 'Task description is required.'

        # Validate priority
        if priority not in ['low', 'medium', 'high']:
            errors['priority'] = 'Please select a valid priority.'

        # Validate due date
        try:
            datetime.strptime(due_date, '%Y-%m-%d')
        except ValueError:
            errors['due_date'] = 'Please enter a valid due date.'

        # If there are no errors
        if not errors:
            messages.success(
                request,
                'Your task details passed validation successfully.'
            )
            return redirect('success')

    return render(request, 'tasks/html_form.html', {
        'errors': errors,
        'form_data': form_data,
    })


# NEW VIEW: Django Forms
def django_task_form(request):

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            messages.success(
                request,
                'Your task details passed validation successfully.'
            )
            return redirect('success')

    else:
        form = TaskForm()

    return render(request, 'tasks/django_form.html', {
        'form': form,
    })


def success(request):
    return render(request, 'tasks/success.html')
