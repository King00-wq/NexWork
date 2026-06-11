from .models import Notification


def create_notification(recipient, notif_type, message):
    Notification.objects.create(
        recipient=recipient,
        notif_type=notif_type,
        message=message,
    )
