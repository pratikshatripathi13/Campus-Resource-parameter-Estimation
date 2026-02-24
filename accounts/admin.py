from django.contrib import admin
from .models import Faculty, Student

@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('get_name', 'department', 'designation', 'max_workload_hours')
    search_fields = ('user__first_name', 'user__last_name', 'department')

    def get_name(self, obj):
        return obj.user.get_full_name()
    get_name.short_description = 'Name'

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('registration_id', 'get_name', 'batch', 'department')
    search_fields = ('registration_id', 'user__first_name', 'user__last_name')

    def get_name(self, obj):
        return obj.user.get_full_name()
    get_name.short_description = 'Name'
