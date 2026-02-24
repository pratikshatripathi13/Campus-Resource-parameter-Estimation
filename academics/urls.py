from django.urls import path
from . import views

app_name = 'academics'

urlpatterns = [
    path('courses/', views.course_list, name='course_list'),
    path('sections/', views.section_list, name='section_list'),
]
