from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.models import User
from django.views.generic import ListView, DetailView, UpdateView, CreateView, DeleteView
from django.urls import reverse_lazy
from .models import POST

class POSTListView(ListView):
    model = POST
    template_name = r'blog\home.html'
    context_object_name = 'posts'
    ordering = ['-date_posted']  

class POSTDetailView(DetailView):
    model = POST
    template_name = r'blog\post_detail.html'

class POSTUpdateView(LoginRequiredMixin, UpdateView):
    model = POST
    fields = ['title', 'text']
    template_name = r'blog\post_form.html'
    success_url = reverse_lazy('blog-home')

    def form_valid(self, form):
        if form.instance.author == self.request.user:
            return super().form_valid(form)
        form.add_error(None, "شما فقط می‌توانید پست‌های خود را ویرایش کنید")
        return self.form_invalid(form)

class POSTCreateView(LoginRequiredMixin, CreateView):
    model = POST
    fields = ['title', 'text']
    template_name = r'blog\post_form.html'
    success_url = reverse_lazy('blog-home')

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class POSTDeleteView(LoginRequiredMixin, DeleteView):
    model = POST
    success_url = reverse_lazy('blog-home')
    template_name = r'blog\post_confirm_delete.html'

    def delete(self, request, *args, **kwargs):
        self.object = self.get_object()
        if self.object.author == request.user:
            return super().delete(request, *args, **kwargs)

        return redirect('blog-home')