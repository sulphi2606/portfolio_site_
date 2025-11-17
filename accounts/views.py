from django.shortcuts import render, get_object_or_404
from django.contrib.auth.models import User
from .models import Profile,Project

def view_profile(request, username):
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=user)
    return render(request, 'accounts/view_profile.html', {'profile': profile})
from django.shortcuts import render, get_object_or_404
from .models import Profile
from django.contrib.auth.models import User

def user_profile(request, username):
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=user)
    return render(request, 'accounts/profile.html', {'profile': profile})
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'accounts/project_list.html', {'projects': projects})