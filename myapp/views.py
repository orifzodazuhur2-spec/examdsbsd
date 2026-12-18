from django.shortcuts import render
from .models import Post
from django.contrib.auth.decorators import login_required

@login_required
def post_list(request):
    posts = Post.objects.all()
    return render(request, 'list.html', {'posts':posts})