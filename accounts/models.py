from django.db import models
from django.contrib.auth.models import User

class Faculty(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)
    max_workload_hours = models.PositiveIntegerField(default=40)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.department})"

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    registration_id = models.CharField(max_length=20, unique=True)
    batch = models.CharField(max_length=20)
    department = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.registration_id})"
