from django.shortcuts import render
from .models import Project

# Create your views here.

def project_list_view(request):
    my_project = Project.objects.all()
    print(my_project)

    context = {
        'queryset': my_project,
    }
    return render(request, 'projects/projectspage.html', context)

def project_detail_view1(request, id=1):
    obj = Project.objects.get(id=id)
    print(obj)
    context = {
        'object1':obj,
    }
    return render(request, 'projects/details1.html', context)

def project_detail_view2(request, id=2):
    obj = Project.objects.get(id=id)
    print(obj)
    context = {
        'object2':obj,
    }
    return render(request, 'projects/details2.html', context)

def project_detail_view3(request, id=3):
    obj = Project.objects.get(id=id)
    print(obj)
    context = {
        'object3':obj,
    }
    return render(request, 'projects/details3.html', context)