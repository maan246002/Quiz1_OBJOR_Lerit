from django.shortcuts import render
from .models import Project
from .models import Info

# Create your views here.

def personal_info(request):
    information = Info.objects.all()
    print(information)

    context = {
        'pi': information,
    }
    return render(request, 'contactpage.html', context)

def project_list_view(request):
    my_project = Project.objects.all()
    print(my_project)

    context = {
        'qs': my_project,
    }
    return render(request, 'projectspage.html', context)

def project_detail_view1(request, id=1):
    obj = Project.objects.get(id=id)
    print(obj)
    context = {
        'object1':obj,
    }
    return render(request, 'details1.html', context)