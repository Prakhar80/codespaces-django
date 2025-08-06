from django.shortcuts import render
from .models import Project, Skill, Education, Experience, Contact

def portfolio(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()
    education = Education.objects.all().order_by('-end_date')
    experience = Experience.objects.all().order_by('-end_date')
    contact_info = Contact.objects.first()
    
    context = {
        'title': 'Ravi - Portfolio',
        'projects': projects,
        'skills': skills,
        'education': education,
        'experience': experience,
        'contact_info': contact_info,
    }
    
    return render(request, 'portfolio/index.html', context)
