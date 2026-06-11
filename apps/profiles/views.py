from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import DetailView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Profile, CompanyProfile, PortfolioProject
from .forms import ProfileForm, CompanyProfileForm, PortfolioProjectForm
from apps.accounts.models import CustomUser


class PublicProfileView(DetailView):
    model = CustomUser
    template_name = "profiles/public_profile.html"
    slug_field = "username"
    slug_url_kwarg = "username"
    context_object_name = "profile_user"

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["profile"] = get_object_or_404(Profile, user=self.object)
        return ctx


@login_required
def edit_profile(request):
    profile = request.user.profile
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if form.is_valid():
        form.save()
        messages.success(request, "Profile updated.")
        return redirect("profiles:edit")
    return render(request, "profiles/edit_profile.html", {"form": form, "profile": profile})


@login_required
def edit_company(request):
    if not request.user.is_client:
        return redirect("profiles:edit")
    profile = request.user.profile
    company, _ = CompanyProfile.objects.get_or_create(profile=profile)
    form = CompanyProfileForm(request.POST or None, request.FILES or None, instance=company)
    if form.is_valid():
        form.save()
        messages.success(request, "Company profile updated.")
        return redirect("profiles:edit_company")
    return render(request, "profiles/edit_company.html", {"form": form, "company": company})


@login_required
def add_portfolio_project(request):
    form = PortfolioProjectForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        project = form.save(commit=False)
        project.profile = request.user.profile
        project.save()
        messages.success(request, "Project added.")
        return redirect("profiles:edit")
    return render(request, "profiles/portfolio_form.html", {"form": form, "action": "Add"})


@login_required
def delete_portfolio_project(request, pk):
    project = get_object_or_404(PortfolioProject, pk=pk, profile=request.user.profile)
    if request.method == "POST":
        project.delete()
        messages.success(request, "Project removed.")
        return redirect("profiles:edit")
    return render(request, "profiles/confirm_delete.html", {"object": project, "type": "project"})
