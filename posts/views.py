from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView, ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post


class HomeView(TemplateView):
    template_name = "posts/home.html"


class PostListView(LoginRequiredMixin, ListView):
    model = Post
    template_name = "posts/post_list.html"
    ordering = ['-created_at', 'title']
    login_url = 'login'
    redirect_field_name = 'post_list'
    context_object_name = "posts"


class PostDetailView(DetailView):
    model = Post
    template_name = "posts/post_detail.html"
    context_object_name = "post"


class PostCreateView(CreateView):
    model = Post
    template_name = "posts/post_create.html"
    fields = ["title", "author", "content"]

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for visible in form.visible_fields():
            visible.field.widget.attrs['class'] = 'border border-black rounded'
        return form


class PostUpdateView(UpdateView):
    model = Post
    template_name = "posts/post_update.html"
    fields = ["title", "content"]


class PostDeletePost(DeleteView):
    model = Post
    template_name = "posts/post_delete.html"
    success_url = reverse_lazy('post_list')
