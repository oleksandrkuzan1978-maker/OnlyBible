from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from .forms import (OnlyBibleUserCreationForm, ProfileForm)

def register(request):
    """Register a new OnlyBible user."""
    if request.user.is_authenticated:
        return redirect('users:profile')

    if request.method == "POST":
        form = OnlyBibleUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('users:login')
    else:
        form = OnlyBibleUserCreationForm()

    return render(request, 'users/register.html', {'form': form},)


@login_required
def profile(request):
    """Display and update the user's profile."""
    if request.method == "POST":
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('users:profile')
    else:
        form = ProfileForm(instance=request.user)

    return render(request, 'users/profile.html', {'form': form},)
