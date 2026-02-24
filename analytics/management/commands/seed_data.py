import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from resources.models import CampusBlock, Classroom, Resource
from accounts.models import Faculty, Student
from academics.models import Course, Section

class Command(BaseCommand):
    help = 'Seeds the database with sample campus data'

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding data...")

        # 1. Create Blocks
        blocks_data = [
            {"name": "Science Block", "capacity": 500, "desc": "Housing the Physics and Chemistry departments."},
            {"name": "Engineering Wing", "capacity": 800, "desc": "Main hub for Computer Science and Mechanical Engineering."},
            {"name": "Arts Hub", "capacity": 300, "desc": "Dedicated space for Humanities and Social Sciences."},
        ]
        blocks = []
        for b in blocks_data:
            block, _ = CampusBlock.objects.get_or_create(
                name=b['name'],
                defaults={'total_capacity': b['capacity'], 'description': b['desc']}
            )
            blocks.append(block)

        # 2. Create Classrooms
        for block in blocks:
            for i in range(1, 6):
                room_no = f"{block.name[0]}{100 + i}"
                Classroom.objects.get_or_create(
                    block=block,
                    room_number=room_no,
                    defaults={
                        'capacity': random.choice([30, 60, 100]),
                        'facility_type': random.choice(['Lecture', 'Lab', 'Seminar'])
                    }
                )

        # 3. Create Faculty
        faculty_names = [
            ("John", "Doe", "Computer Science", "Professor"),
            ("Jane", "Smith", "Physics", "Associate Professor"),
            ("Robert", "Brown", "Mechanical Engineering", "Lecturer"),
            ("Emily", "White", "History", "Professor"),
        ]
        faculties = []
        for first, last, dept, desig in faculty_names:
            username = f"{first.lower()}.{last.lower()}"
            user, created = User.objects.get_or_create(username=username, defaults={
                'first_name': first, 'last_name': last, 'email': f"{username}@campus.edu"
            })
            if created:
                user.set_password("password123")
                user.save()
            faculty, _ = Faculty.objects.get_or_create(
                user=user,
                defaults={'department': dept, 'designation': desig, 'max_workload_hours': 40}
            )
            faculties.append(faculty)

        # 4. Create Students
        student_names = [
            ("Alice", "Green", "2024-001", "CS2024", "Computer Science"),
            ("Bob", "Yellow", "2024-002", "PH2024", "Physics"),
            ("Charlie", "Blue", "2024-003", "ME2024", "Mechanical Engineering"),
            ("David", "Grey", "2024-004", "HI2024", "History"),
            ("Eve", "Black", "2024-005", "CS2024", "Computer Science"),
        ]
        students = []
        for first, last, reg_id, batch, dept in student_names:
            username = f"st.{first.lower()}"
            user, created = User.objects.get_or_create(username=username, defaults={
                'first_name': first, 'last_name': last, 'email': f"{username}@campus.edu"
            })
            if created:
                user.set_password("password123")
                user.save()
            student, _ = Student.objects.get_or_create(
                user=user,
                registration_id=reg_id,
                defaults={'batch': batch, 'department': dept}
            )
            students.append(student)

        # 5. Create Courses
        courses_data = [
            ("Algorithms", "CS101", 4),
            ("Quantum Physics", "PH301", 3),
            ("Thermodynamics", "ME202", 4),
            ("World History", "HI105", 3),
        ]
        courses = []
        for name, code, creds in courses_data:
            course, _ = Course.objects.get_or_create(
                code=code,
                defaults={'name': name, 'credits': creds}
            )
            courses.append(course)

        # 6. Create Sections
        classrooms = Classroom.objects.all()
        for i, course in enumerate(courses):
            faculty = faculties[i % len(faculties)]
            classroom = classrooms[i % len(classrooms)]
            section, created = Section.objects.get_or_create(
                course=course,
                faculty=faculty,
                defaults={
                    'classroom': classroom,
                    'day_of_week': random.choice(['Mon', 'Tue', 'Wed', 'Thu', 'Fri']),
                    'start_time': "09:00:00",
                    'end_time': "11:00:00",
                }
            )
            if created:
                # Add random students to sections
                section.students.set(random.sample(students, k=random.randint(2, len(students))))

        # 7. Create Resources
        resources_data = [
            ("Central Chem Lab", "Lab", "High-precision chemistry analyzers"),
            ("Robotics Lab 1", "Lab", "Industrial robotic arms and sensors"),
            ("Projector Set A", "Equipment", "4K Ultra-short-throw projectors"),
            ("Physics Lab A", "Lab", "Quantum optics equipment"),
        ]
        for name, r_type, desc in resources_data:
            Resource.objects.get_or_create(
                name=name,
                defaults={'resource_type': r_type, 'description': desc}
            )

        self.stdout.write(self.style.SUCCESS("Database seeded successfully!"))
