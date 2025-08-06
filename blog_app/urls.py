from django.contrib import admin
from django.urls import path
from .views import (
    POSTCreateView,
    POSTDeleteView,
    POSTDetailView,
    POSTListView,
    POSTUpdateView
    )

urlpatterns = [

    path('',POSTListView.as_view(), name='blog-home'),

    path('post/<int:pk>/', POSTDetailView.as_view(), name='post-detail'),

    path('post/new/', POSTCreateView.as_view(), name='post-create'),

    path('post/<int:pk>/update/', POSTUpdateView.as_view(), name='post-update'),

    path('post/<int:pk>/delete/', POSTDeleteView.as_view(), name='post-delete'),

]
