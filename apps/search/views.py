from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
from django.db.models import Q
from apps.jobs.models import Job
from apps.accounts.models import CustomUser
from apps.profiles.models import Skill


@login_required
def search(request):
    query = request.GET.get("q", "").strip()
    tab = request.GET.get("tab", "jobs")
    jobs, users, skills = [], [], []

    if query:
        if tab == "jobs":
            search_vector = SearchVector("title", weight="A") + SearchVector("description", weight="B")
            search_query = SearchQuery(query)
            jobs = (
                Job.objects.annotate(rank=SearchRank(search_vector, search_query))
                .filter(Q(rank__gte=0.1) | Q(title__icontains=query), is_active=True)
                .select_related("posted_by__profile__company")
                .order_by("-rank")[:20]
            )
        elif tab == "people":
            users = (
                CustomUser.objects.filter(
                    Q(username__icontains=query) | Q(profile__bio__icontains=query)
                )
                .select_related("profile")
                .exclude(pk=request.user.pk)[:20]
            )
        elif tab == "skills":
            skills = Skill.objects.filter(name__icontains=query)[:20]

    return render(request, "search/results.html", {
        "query": query,
        "tab": tab,
        "jobs": jobs,
        "users": users,
        "skills": skills,
    })
