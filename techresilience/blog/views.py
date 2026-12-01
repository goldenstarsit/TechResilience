from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Post, Category, Tag
from django.core.paginator import Paginator

def post_list(request):
    posts = Post.objects.filter(status='published')
    page_obj = paginate_posts(request, posts)
    return render(request, 'blog/post_list.html', {
        'posts': page_obj,
        'page_obj': page_obj,
        'page_title': 'Latest Articles',
    })


def post_detail(request, slug):
    post = get_object_or_404(
        Post,
        slug=slug,
        status='published'
    )

    return render(request, 'blog/post_detail.html', {
        'post': post
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)

    posts = Post.objects.filter(
        category=category,
        status='published'
    )
    page_obj = paginate_posts(request, posts)
    return render(request, 'blog/post_list.html', {
        'posts': page_obj,
        'page_obj': page_obj,
        'page_title': category.name,
    })


def tag_detail(request, slug):
    tag = get_object_or_404(Tag, slug=slug)

    posts = Post.objects.filter(
        tags=tag,
        status='published'
    )
    page_obj = paginate_posts(request, posts)
    return render(request, 'blog/post_list.html', {
        'posts': page_obj,
        'page_obj': page_obj,
        'page_title': f'Tag: {tag.name}',
    })


def search_posts(request):
    query = request.GET.get('q', '').strip()

    posts = Post.objects.filter(status='published')

    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query)
        ).distinct()
    page_obj = paginate_posts(request, posts)
    return render(request, 'blog/search_results.html', {
        'posts': page_obj,
        'page_obj': page_obj,
        'query': query,
        'page_title': 'Search Results',
    })


def paginate_posts(request, posts):
    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    return paginator.get_page(page_number)
