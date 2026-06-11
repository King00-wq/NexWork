from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Notification


@login_required
def notification_list(request):
    notifications = Notification.objects.filter(recipient=request.user).select_related("recipient")
    Notification.objects.filter(recipient=request.user, is_read=False).update(is_read=True)
    return render(request, "notifications/list.html", {"notifications": notifications})


@login_required
def notification_badge(request):
    count = Notification.objects.filter(recipient=request.user, is_read=False).count()
    return render(request, "partials/notification_badge.html", {"unread_notifications_count": count})
