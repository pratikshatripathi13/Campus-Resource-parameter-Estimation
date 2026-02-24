from django.urls import path
from . import views

app_name = 'analytics'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('estimate/', views.run_estimation, name='run_estimation'),
    path('audit/', views.audit_log_view, name='audit_logs'),
    path('saved-estimations/', views.saved_estimations, name='saved_estimations'),
    path('import/', views.import_data, name='import_data'),
]
