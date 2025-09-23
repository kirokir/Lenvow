from django.shortcuts import render, get_object_or_404
from .models import BlogPost
import markdown

def blog_index_view(request):
    posts = BlogPost.objects.all()
    context = {
        'posts': posts,
    }
    return render(request, 'blog/blog_index.html', context)

def blog_post_detail_view(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    # Convert Markdown body to HTML
    post.body_html = markdown.markdown(post.body)
    context = {
        'post': post,
    }
    return render(request, 'blog/blog_post_detail.html', context)