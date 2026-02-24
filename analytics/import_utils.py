import csv
import io
from django.contrib.auth.models import User
from accounts.models import Faculty, Student
from academics.models import Course, Section
from resources.models import CampusBlock, Classroom, Resource

def import_university_data(csv_file, entity_type):
    """
    Imports university data from a CSV file.
    entity_type: 'faculty', 'student', 'course', 'resource'
    """
    decoded_file = csv_file.read().decode('utf-8')
    io_string = io.StringIO(decoded_file)
    reader = csv.DictReader(io_string)
    
    results = {'count': 0, 'errors': []}
    
    for row in reader:
        try:
            if entity_type == 'faculty':
                user, _ = User.objects.get_or_create(
                    username=row['username'],
                    defaults={'email': row.get('email', ''), 'first_name': row.get('first_name', ''), 'last_name': row.get('last_name', '')}
                )
                if row.get('password'):
                    user.set_password(row['password'])
                    user.save()
                Faculty.objects.update_or_create(user=user, defaults={'department': row.get('department', 'General')})
                
            elif entity_type == 'course':
                Course.objects.update_or_create(
                    code=row['code'],
                    defaults={'name': row['name'], 'credits': int(row.get('credits', 3)), 'description': row.get('description', '')}
                )
                
            elif entity_type == 'resource':
                Resource.objects.update_or_create(
                    name=row['name'],
                    defaults={'resource_type': row.get('type', 'Equipment'), 'description': row.get('description', ''), 'is_available': True}
                )
            
            results['count'] += 1
        except Exception as e:
            results['errors'].append(f"Row {results['count'] + 1}: {str(e)}")
            
    return results
