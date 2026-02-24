from django.urls import path
from . import views

app_name = 'resources'

urlpatterns = [
    path('blocks/', views.block_list, name='block_list'),
    path('blocks/<int:pk>/', views.block_detail, name='block_detail'),
    path('classrooms/', views.classroom_list, name='classroom_list'),
    path('book/', views.booking_request, name='booking_request'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('manage-bookings/', views.manage_bookings, name='manage_bookings'),
]
