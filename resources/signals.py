from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import BookingRequest
from analytics.models import AuditLog

@receiver(post_save, sender=BookingRequest)
def log_booking_status_change(sender, instance, created, **kwargs):
    if created:
        action = "Created Booking Request"
    else:
        action = f"Updated Booking Status to {instance.status}"
    
    AuditLog.objects.create(
        user=instance.user,
        action=action,
        model_name="BookingRequest",
        object_id=instance.id,
        details=f"Resource: {instance.resource or instance.classroom}, Purpose: {instance.purpose[:50]}"
    )
