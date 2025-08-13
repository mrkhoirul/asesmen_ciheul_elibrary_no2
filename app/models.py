from django.db import models
from django.contrib.auth import get_user_model
from django.conf import settings
from django.urls import reverse

import os
import shutil

User = get_user_model()

class Book(models.Model):
    file = models.FileField(upload_to='books/files/')
    title = models.CharField(max_length=400)
    description = models.TextField(blank=True)
    author = models.CharField(max_length=200, blank=True)
    genre = models.CharField(max_length=100, blank=True)
    year = models.PositiveSmallIntegerField(null=True, blank=True)
    pages = models.PositiveIntegerField(null=True, blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    cover_image = models.ImageField(upload_to='books/covers/', blank=True, null=True)
    favorites = models.ManyToManyField(User, related_name='favorite_books', blank=True)
    relevant_words = models.JSONField(null=True, blank=True)
    analysis_status = models.CharField(max_length=20, null=True, blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('book_detail', args=[str(self.id)])

    def has_analysis(self):
        return bool(self.relevant_words and len(self.relevant_words) > 0)
    
    def get_pages_folder_path(self):
        return os.path.join(settings.MEDIA_ROOT, 'books', 'pages', str(self.id))
    
    def save(self, *args, **kwargs):
        try:
            old_instance = Book.objects.get(pk=self.pk)
        except Book.DoesNotExist:
            old_instance = None

        if old_instance:
            if old_instance.file and old_instance.file != self.file:
                if os.path.isfile(old_instance.file.path):
                    os.remove(old_instance.file.path)

            if old_instance.cover_image and old_instance.cover_image != self.cover_image:
                if os.path.isfile(old_instance.cover_image.path):
                    os.remove(old_instance.cover_image.path)

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        if self.file and os.path.isfile(self.file.path):
            os.remove(self.file.path)

        if self.cover_image and os.path.isfile(self.cover_image.path):
            os.remove(self.cover_image.path)

        pages_dir = self.get_pages_folder_path()
        if os.path.isdir(pages_dir):
            shutil.rmtree(pages_dir)

        return super().delete(*args, **kwargs)