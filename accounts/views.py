from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import Group
from .models import Faculty, Student

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = request.POST.get('role')
            if role == 'faculty':
                group = Group.objects.get_or_create(name='Faculty')[0]
                user.groups.add(group)
                Faculty.objects.create(user=user)
            else:
                group = Group.objects.get_or_create(name='Student')[0]
                user.groups.add(group)
                Student.objects.create(user=user, registration_id=f"ST-{user.id}")
            login(request, user)
            return redirect('analytics:dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('analytics:dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('accounts:login')

def profile_view(request):
    return render(request, 'accounts/profile.html')

def faculty_list(request):
    faculties = Faculty.objects.all()
    return render(request, 'accounts/faculty_list.html', {'faculty': faculties})

def student_list(request):
    students = Student.objects.all()
    return render(request, 'accounts/student_list.html', {'students': students})
