from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from .forms import SignUpForm


def signup(request):
    if request.user.is_authenticated:
        return redirect('task_list')

    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Account created successfully. Please log in.'
            )
            return redirect('login')
    else:
        form = SignUpForm()

    return render(request, 'accounts/signup.html', {'form': form})


@require_POST
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')