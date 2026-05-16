from django.urls import path
from .views import BookListView, BookDetailView

urlpatterns = [
    path('books/', BookListView.as_view(), name='book-list'),

    # OPTIONAL
    path('books/<int:pk>/', BookDetailView.as_view(), name='book-detail'),
]