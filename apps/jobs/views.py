from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import CreateView, UpdateView, DeleteView, ListView, DetailView
from django.urls import reverse_lazy
from django.contrib import messages
from django.http import JsonResponse
from .models import Job, Application, SavedJob
from .forms import JobForm, ApplicationForm
from apps.notifications.utils import create_notification


class JobListView(LoginRequiredMixin, ListView):
    model = Job
    template_name = "jobs/job_list.html"
    context_object_name = "jobs"
    paginate_by = 12

    def get_queryset(self):
        qs = Job.objects.filter(is_active=True).select_related(
            "posted_by__profile__company"
        ).prefetch_related("skills_required")
        job_type = self.request.GET.get("type")
        location_type = self.request.GET.get("location")
        if job_type:
            qs = qs.filter(job_type=job_type)
        if location_type:
            qs = qs.filter(location_type=location_type)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        if self.request.user.is_authenticated:
            ctx["saved_job_ids"] = set(
                SavedJob.objects.filter(user=self.request.user).values_list("job_id", flat=True)
            )
            ctx["applied_job_ids"] = set(
                Application.objects.filter(applicant=self.request.user).values_list("job_id", flat=True)
            )
        return ctx


class JobDetailView(LoginRequiredMixin, DetailView):
    model = Job
    template_name = "jobs/job_detail.html"
    context_object_name = "job"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        user = self.request.user
        ctx["application_form"] = ApplicationForm()
        ctx["has_applied"] = Application.objects.filter(job=self.object, applicant=user).exists()
        ctx["is_saved"] = SavedJob.objects.filter(job=self.object, user=user).exists()
        return ctx


class JobCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Job
    form_class = JobForm
    template_name = "jobs/job_form.html"
    success_url = reverse_lazy("dashboard:index")

    def test_func(self):
        return self.request.user.is_client

    def form_valid(self, form):
        form.instance.posted_by = self.request.user
        messages.success(self.request, "Job posted successfully.")
        return super().form_valid(form)


class JobUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Job
    form_class = JobForm
    template_name = "jobs/job_form.html"

    def test_func(self):
        job = self.get_object()
        return self.request.user == job.posted_by

    def get_success_url(self):
        return reverse_lazy("jobs:detail", kwargs={"pk": self.object.pk})


class JobDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Job
    template_name = "jobs/job_confirm_delete.html"
    success_url = reverse_lazy("dashboard:index")

    def test_func(self):
        return self.request.user == self.get_object().posted_by


@login_required
def apply_to_job(request, pk):
    job = get_object_or_404(Job, pk=pk, is_active=True)
    if request.user.is_client:
        messages.error(request, "Clients cannot apply to jobs.")
        return redirect("jobs:detail", pk=pk)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, "You've already applied.")
        return redirect("jobs:detail", pk=pk)
    form = ApplicationForm(request.POST)
    if form.is_valid():
        app = form.save(commit=False)
        app.job = job
        app.applicant = request.user
        app.save()
        create_notification(
            recipient=job.posted_by,
            notif_type="application",
            message=f"{request.user.username} applied to your job: {job.title}",
        )
        messages.success(request, "Application submitted!")
    return redirect("jobs:detail", pk=pk)


@login_required
def toggle_save_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    obj, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    if not created:
        obj.delete()
        saved = False
    else:
        saved = True
    if request.htmx:
        return render(request, "partials/save_button.html", {"job": job, "is_saved": saved})
    return redirect("jobs:detail", pk=pk)


@login_required
def update_application_status(request, pk):
    app = get_object_or_404(Application, pk=pk, job__posted_by=request.user)
    status = request.POST.get("status")
    if status in dict(Application.STATUS_CHOICES):
        app.status = status
        app.save()
        create_notification(
            recipient=app.applicant,
            notif_type="status_change",
            message=f"Your application for '{app.job.title}' has been {status}.",
        )
        messages.success(request, "Status updated.")
    return redirect("dashboard:index")
