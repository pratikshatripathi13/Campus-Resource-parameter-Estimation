from django.contrib import admin
from .models import Course, Section

class SectionInline(admin.StackedInline):
    model = Section
    extra = 1

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'credits')
    search_fields = ('code', 'name')
    inlines = [SectionInline]

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    list_display = ('course', 'faculty', 'classroom', 'day_of_week', 'start_time')
    list_filter = ('day_of_week', 'course')
    filter_horizontal = ('students',)
