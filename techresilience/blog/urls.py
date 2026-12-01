from django.urls import path
from . import views

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('article/<slug:slug>/', views.post_detail, name='post_detail'),
]
