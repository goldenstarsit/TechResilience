from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Post, Category, Tag
from django.core.paginator import Paginator
from django.http import HttpResponse

def post_list(request):
    posts = Post.objects.filter(status='published')
    page_obj = paginate_posts(request, posts)
    return render(request, 'blog/post_list.html', {
        'posts': page_obj,
        'page_obj': page_obj,
        'page_title': 'Latest Articles',
    })


def articles(request):
    return post_list(request)


def about(request):
    return render(request, 'blog/about.html', {
        'page_title': 'About Us',
    })


def contact(request):
    return render(request, 'blog/contact.html', {
        'page_title': 'Contact Us',
    })


def post_detail(request, slug):
    post = get_object_or_404(
        Post,
        slug=slug,
        status='published'
    )
    related_posts = Post.objects.filter(
        status='published'
    ).exclude(pk=post.pk)

    if post.category or post.tags.exists():
        related_filter = Q()

        if post.category:
            related_filter |= Q(category=post.category)

        if post.tags.exists():
            related_filter |= Q(tags__in=post.tags.all())

        related_posts = related_posts.filter(
            related_filter
        ).distinct()[:3]
    else:
        related_posts = Post.objects.none()
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'related_posts': related_posts,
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
        'category': category,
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


def robots_txt(request):
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Sitemap: http://127.0.0.1:8000/sitemap.xml\n"
    )
    return HttpResponse(content, content_type="text/plain")
