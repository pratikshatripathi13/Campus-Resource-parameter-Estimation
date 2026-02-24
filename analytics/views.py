from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from .utils import get_capacity_utilization, get_faculty_workload
from .models import EstimationRecord, AuditLog
import json

def dashboard(request):
    utilization_data = get_capacity_utilization()
    workload_data = get_faculty_workload()
    
    context = {
        'utilization': utilization_data,
        'workload': workload_data,
    }
    return render(request, 'analytics/dashboard.html', context)

@login_required
def run_estimation(request):
    if request.method == 'POST':
        # Simple simulation logic
        capacity = int(request.POST.get('capacity', 0))
        demand = int(request.POST.get('demand', 0))
        efficiency = round((demand / capacity * 100), 2) if capacity > 0 else 0
        
        results = {
            'utilization': efficiency,
            'status': 'Optimal' if 60 <= efficiency <= 85 else 'Critical',
            'recommendation': 'Add more slots' if efficiency > 85 else 'Optimize current'
        }
        
        if request.POST.get('save') == 'true':
            EstimationRecord.objects.create(
                user=request.user,
                title=request.POST.get('title', 'Quick Estimation'),
                inputs={'capacity': capacity, 'demand': demand},
                results=results
            )
            return redirect('analytics:saved_estimations')
            
        return render(request, 'analytics/run_estimation.html', {'results': results, 'inputs': request.POST})
        
    return render(request, 'analytics/run_estimation.html')

@login_required
def saved_estimations(request):
    records = EstimationRecord.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'analytics/saved_estimations.html', {'records': records})

@user_passes_test(lambda u: u.is_superuser)
def audit_log_view(request):
    logs = AuditLog.objects.all().order_by('-timestamp')
    return render(request, 'analytics/audit_logs.html', {'logs': logs})

from .import_utils import import_university_data

@login_required
@user_passes_test(lambda u: u.is_superuser)
def import_data(request):
    error = None
    if request.method == 'POST':
        # Re-authentication check
        password = request.POST.get('admin_password')
        if not request.user.check_password(password):
            return render(request, 'analytics/import_data.html', {
                'error': 'Invalid administrator password. Access denied.',
            })

        if request.FILES.get('csv_file'):
            entity_type = request.POST.get('entity_type')
            csv_file = request.FILES['csv_file']
            results = import_university_data(csv_file, entity_type)
            return render(request, 'analytics/import_data.html', {
                'results': results,
                'success': True
            })
            
    return render(request, 'analytics/import_data.html')
