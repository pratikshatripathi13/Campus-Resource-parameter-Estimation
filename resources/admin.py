from django.contrib import admin
from .models import CampusBlock, Classroom

class ClassroomInline(admin.TabularInline):
    model = Classroom
    extra = 1

@admin.register(CampusBlock)
class CampusBlockAdmin(admin.ModelAdmin):
    list_display = ('name', 'total_capacity')
    inlines = [ClassroomInline]

@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'block', 'capacity', 'facility_type')
    list_filter = ('block', 'facility_type')
    search_fields = ('room_number',)
