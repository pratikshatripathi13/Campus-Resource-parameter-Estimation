from django.shortcuts import render
from .models import Course, Section

def course_list(request):
    courses = Course.objects.all()
    return render(request, 'academics/course_list.html', {'courses': courses})

def section_list(request):
    sections = Section.objects.all()
    return render(request, 'academics/section_list.html', {'sections': sections})
