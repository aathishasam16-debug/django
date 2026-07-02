from django.urls import path
from .views import author_create, author_fetch, author_update, author_delete, author_get

urlpatterns = [
    path('create/', author_create, name='author_create'),
    path('fetch/', author_fetch, name='author_fetch'),
    path('update/<int:pk>/', author_update, name='author_update'),
    path('delete/<int:pk>/', author_delete, name='author_delete'),
    path('get/<int:pk>/', author_get, name='author_get')
]