from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db import transaction
from django.contrib import messages
from .models import Post, Like, Comment
from .forms import PostForm, CommentForm
from apps.notifications.utils import create_notification


@login_required
def feed(request):
    posts = Post.objects.select_related("author__profile").prefetch_related("comments__author__profile").all()
    paginator = Paginator(posts, 15)
    page = paginator.get_page(request.GET.get("page"))
    liked_ids = set(Like.objects.filter(user=request.user).values_list("post_id", flat=True))
    form = PostForm()
    return render(request, "social/feed.html", {
        "page_obj": page,
        "form": form,
        "liked_ids": liked_ids,
        "comment_form": CommentForm(),
    })


@login_required
def create_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            if request.htmx:
                liked_ids = set(Like.objects.filter(user=request.user).values_list("post_id", flat=True))
                return render(request, "partials/post_card.html", {
                    "post": post, "liked_ids": liked_ids, "comment_form": CommentForm()
                })
            return redirect("social:feed")
    return redirect("social:feed")


@login_required
def toggle_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    with transaction.atomic():
        like, created = Like.objects.get_or_create(user=request.user, post=post)
        if not created:
            like.delete()
            Post.objects.filter(pk=pk).update(like_count=post.like_count - 1)
            post.like_count = max(0, post.like_count - 1)
            liked = False
        else:
            Post.objects.filter(pk=pk).update(like_count=post.like_count + 1)
            post.like_count += 1
            liked = True
            if post.author != request.user:
                create_notification(
                    recipient=post.author,
                    notif_type="like",
                    message=f"{request.user.username} liked your post.",
                )
    if request.htmx:
        return render(request, "partials/like_button.html", {"post": post, "liked": liked})
    return redirect("social:feed")


@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()
        if post.author != request.user:
            create_notification(
                recipient=post.author,
                notif_type="comment",
                message=f"{request.user.username} commented on your post.",
            )
        if request.htmx:
            return render(request, "partials/comment.html", {"comment": comment})
    return redirect("social:feed")
