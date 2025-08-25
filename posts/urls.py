from django.urls import path
from .views import (
    HomeView,
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeletePost,
)


urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('posts/', PostListView.as_view(), name='post_list'),
    path('post/create/', PostCreateView.as_view(), name='post_create'),
    path('post/detail/<int:pk>/', PostDetailView.as_view(), name="post_detail"),
    path('post/detail/<int:pk>/update/',
         PostUpdateView.as_view(), name="post_update"),
    path('post/detail/<int:pk>/delete/',
         PostDeletePost.as_view(), name="post_delete"),

]
