from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('articles/', views.articles, name='articles'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('search/', views.search_posts, name='search_posts'),
    path('article/<slug:slug>/', views.post_detail, name='post_detail'),
    path('category/<slug:slug>/', views.category_detail, name='category_detail'),
    path('tag/<slug:slug>/', views.tag_detail, name='tag_detail'),
    path('robots.txt', views.robots_txt, name='robots_txt'),
]
