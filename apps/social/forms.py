from django import forms
from .models import Post, Comment


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ("content", "image")
        widgets = {
            "content": forms.Textarea(attrs={
                "rows": 3,
                "class": "nw-input",
                "placeholder": "Share an update, milestone, or thought...",
            }),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ("content",)
        widgets = {
            "content": forms.TextInput(attrs={
                "class": "nw-input",
                "placeholder": "Write a comment...",
            }),
        }
