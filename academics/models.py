from django.db import models
from accounts.models import Faculty, Student
from resources.models import Classroom

class Course(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    credits = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.code} - {self.name}"

class Section(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='sections')
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='sections')
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='sections')
    students = models.ManyToManyField(Student, related_name='enrolled_sections')
    day_of_week = models.CharField(max_length=10, choices=[
        ('Mon', 'Monday'), ('Tue', 'Tuesday'), ('Wed', 'Wednesday'),
        ('Thu', 'Thursday'), ('Fri', 'Friday'), ('Sat', 'Saturday')
    ])
    start_time = models.TimeField()
    end_time = models.TimeField()

    def __str__(self):
        return f"{self.course.code} Section by {self.faculty.user.last_name}"
