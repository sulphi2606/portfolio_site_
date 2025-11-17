from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=255, help_text="Comma-separated skills")
    contact_email = models.EmailField()
    phone_number = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.full_name



class Education(models.Model):
    profile = models.ForeignKey('Profile', on_delete=models.CASCADE, related_name='educations')
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=100)
    year = models.CharField(max_length=4)

    def __str__(self):
        return f"{self.degree} at {self.institution}"

class Experience(models.Model):
    profile = models.ForeignKey('Profile', on_delete=models.CASCADE, related_name='experiences')
    title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    duration = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"{self.title} at {self.company}"

class Certification(models.Model):
    profile = models.ForeignKey('Profile', on_delete=models.CASCADE, related_name='certifications')
    name = models.CharField(max_length=100)
    issuer = models.CharField(max_length=100)
    date = models.DateField()

    def __str__(self):
        return f"{self.name} by {self.issuer}"
    
from django.shortcuts import render
#from .models import Project  # Ensure Project model exists

   
class Project(models.Model):
    profile = models.ForeignKey('Profile', on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=200)
    description = models.TextField()
    tech_stack = models.CharField(max_length=255, null=True, blank=True)
    tools_used = models.CharField(max_length=255, blank=True)
    github_link = models.URLField(blank=True)       # Or project_link
    live_demo = models.URLField(blank=True)
    image = models.ImageField(upload_to='project_images/', blank=True, null=True)

    def __str__(self):
        return f"{self.title} - {self.profile.user.username}"

def project_list(request):
    projects = Project.objects.all()
    return render(request, 'project_list.html', {'projects': projects})