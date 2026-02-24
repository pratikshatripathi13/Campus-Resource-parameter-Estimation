from django.db import models

class CampusBlock(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    total_capacity = models.PositiveIntegerField(help_text="Total seating capacity across all classrooms in this block")

    def __str__(self):
        return self.name

class Classroom(models.Model):
    block = models.ForeignKey(CampusBlock, on_delete=models.CASCADE, related_name='classrooms')
    room_number = models.CharField(max_length=20)
    capacity = models.PositiveIntegerField()
    facility_type = models.CharField(max_length=50, choices=[
        ('Lecture', 'Lecture Hall'),
        ('Lab', 'Laboratory'),
        ('Seminar', 'Seminar Room'),
    ], default='Lecture')

    class Meta:
        unique_together = ('block', 'room_number')

    def __str__(self):
        return f"{self.block.name} - {self.room_number}"

class Resource(models.Model):
    RESOURCE_TYPES = [
        ('Equipment', 'Equipment'),
        ('Lab', 'Laboratory'),
        ('Software', 'Software License'),
        ('Room', 'Alternative Room'),
    ]
    name = models.CharField(max_length=100)
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES)
    description = models.TextField(blank=True)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.resource_type})"

class BookingRequest(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE, null=True, blank=True)
    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, null=True, blank=True)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    purpose = models.TextField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Request by {self.user.username} for {self.resource or self.classroom}"
