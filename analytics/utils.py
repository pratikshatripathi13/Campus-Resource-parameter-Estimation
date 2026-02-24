from django.db.models import Sum, Count
from resources.models import CampusBlock, Classroom
from accounts.models import Faculty
from academics.models import Section

def get_capacity_utilization():
    """Calculates utilization for each block."""
    blocks = CampusBlock.objects.all()
    stats = []
    for block in blocks:
        total_capacity = block.total_capacity
        # Current occupancy is the sum of students in all active sessions in this block
        current_occupancy = Section.objects.filter(classroom__block=block).aggregate(total_students=Count('students'))['total_students'] or 0
        
        utilization = (current_occupancy / total_capacity * 100) if total_capacity > 0 else 0
        stats.append({
            'name': block.name,
            'capacity': total_capacity,
            'occupancy': current_occupancy,
            'utilization': min(round(utilization, 2), 100)
        })
    return stats

def get_faculty_workload():
    """Calculates workload for each faculty member."""
    faculties = Faculty.objects.all()
    stats = []
    for faculty in faculties:
        # Simple workload: count of sections assigned
        # More complex: sum of course credits or hours
        sections_count = faculty.sections.count()
        workload_percentage = (sections_count / 5 * 100) # Assuming 5 sections is max load for simplicity
        
        stats.append({
            'name': faculty.user.get_full_name(),
            'sections': sections_count,
            'max_load': 5,
            'workload': min(round(workload_percentage, 2), 100)
        })
    return stats
