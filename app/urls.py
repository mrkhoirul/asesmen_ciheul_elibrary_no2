from django.urls import path, re_path
from . import views

urlpatterns = [
    path('', views.IndexListView.as_view(), name='home'),
    path('book/upload/', views.BookUploadView.as_view(), name='book_upload'),
    path('book/<int:pk>/', views.BookDetailView.as_view(), name='book_detail'),
    path('book/<int:pk>/preview/', views.preview_book, name='book_preview'),
    path('book/<int:pk>/edit/', views.BookEditView.as_view(), name='book_edit'),
    path('book/<int:pk>/delete/', views.BookDeleteView.as_view(), name='book_delete'),

    path('book/<int:pk>/status/', views.check_analysis_status, name='check_analysis_status'),
]