from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from apps.jobs.models import Job, Application, SavedJob
from apps.social.models import Post


@login_required
def index(request):
    user = request.user
    ctx = {"user": user}

    if user.is_client:
        jobs = Job.objects.filter(posted_by=user).annotate(
            app_count=Count("applications")
        ).order_by("-created_at")
        recent_applications = Application.objects.filter(
            job__posted_by=user
        ).select_related("applicant__profile", "job").order_by("-applied_at")[:10]
        ctx.update({
            "jobs": jobs,
            "total_jobs": jobs.count(),
            "total_applications": Application.objects.filter(job__posted_by=user).count(),
            "pending_applications": Application.objects.filter(job__posted_by=user, status="pending").count(),
            "recent_applications": recent_applications,
        })
    else:
        applications = Application.objects.filter(applicant=user).select_related("job__posted_by__profile__company").order_by("-applied_at")
        saved = SavedJob.objects.filter(user=user).select_related("job__posted_by__profile__company")
        ctx.update({
            "applications": applications,
            "total_applications": applications.count(),
            "pending": applications.filter(status="pending").count(),
            "accepted": applications.filter(status="accepted").count(),
            "saved_jobs": saved,
        })

    return render(request, "dashboard/index.html", ctx)
