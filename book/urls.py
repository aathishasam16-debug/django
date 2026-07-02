from django.urls import path
from .views import book_name_count,book_create,book_update,book_delete,book_get,book_tittle,book_price,book_data,book_fetch

urlpatterns = [
    path('create/', book_create, name='book_create'),
    path('fetch/',book_fetch,name='book_fetch'),
    path('update/<int:pk>/', book_update, name='book_update'), 
    path('delete/<int:pk>/', book_delete, name='book_delete'),
    path('get/<int:pk>/', book_get, name='book_get'),
    path('price/',book_price,name='book_price'),
    path('data/', book_data, name='book_data'),
    path('title/', book_tittle, name='book_tittle'),
    path('count/',book_name_count,name='book_name_count'),
]