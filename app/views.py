from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.core.paginator import Paginator
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET

import fitz
import os
import re
import threading
from PIL import Image
import pytesseract
from gensim import corpora, models
from io import BytesIO

from .models import Book
from .forms import BookForm

class IndexListView(ListView):
    model = Book
    template_name = 'index.html'
    paginate_by = 5

    def get_queryset(self):
        q = self.request.GET.get('q')
        if q:
            return Book.objects.filter(
                Q(title__icontains=q) | Q(description__icontains=q) | Q(year__icontains=q)
            ).order_by('-uploaded_at')
        return Book.objects.all().order_by('-uploaded_at')
    
class BookUploadView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        request = self.request
        form.instance.uploaded_by = request.user
        response = super().form_valid(form)
        book = self.object
        if book.file:
            matrx = fitz.Matrix(2, 2)
            doc = fitz.open(book.file.path)
            pages_dir = os.path.join(settings.MEDIA_ROOT, 'books', 'pages', str(book.id))
            os.makedirs(pages_dir, exist_ok=True)
            for page_num in range(len(doc)):
                page = doc.load_page(page_num)
                pix = page.get_pixmap(matrix=matrx)
                img_path = os.path.join(pages_dir, f'page_{page_num + 1}.png')
                pix.save(img_path)
                if page_num == 0:
                    cover_dir = os.path.join(settings.MEDIA_ROOT, 'books', 'covers')
                    os.makedirs(cover_dir, exist_ok=True)
                    cover_path = os.path.join(cover_dir, f'cover_{book.id}.png')
                    pix.save(cover_path)
                    book.cover_image.name = os.path.relpath(cover_path, settings.MEDIA_ROOT)
                    book.save(update_fields=['cover_image'])
            doc.close()
        return response
    
@csrf_exempt
def start_analysis(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    pdf_path = os.path.join(settings.MEDIA_ROOT, str(book.file))

    if os.path.exists(pdf_path):
        threading.Thread(target=BookDetailView().background_analyze, args=(book.id, pdf_path)).start()
        return JsonResponse({"status": "started"})
    else:
        return JsonResponse({"status": "error", "message": "File tidak ditemukan"})
    
def get_relevant_words_status(request, book_id):
    try:
        book = Book.objects.get(id=book_id)
        if book.relevant_words:
            return JsonResponse({"status": "done", "words": book.relevant_words})
        else:
            return JsonResponse({"status": "processing"})
    except Book.DoesNotExist:
        return JsonResponse({"status": "error"})
    
class BookDetailView(DetailView):
    model = Book
    template_name = 'book_detail.html'

    def extract_text_from_pdf(self, pdf_path, max_pages=25):
        text = ""
        try:
            pdf_document = fitz.open(pdf_path)
            total_pages = min(max_pages, len(pdf_document))
            for page_num in range(total_pages):
                page = pdf_document[page_num]
                page_text = page.get_text()

                if not page_text.strip():
                    pix = page.get_pixmap()
                    img = Image.open(BytesIO(pix.tobytes("png")))
                    page_text = pytesseract.image_to_string(img, lang="ind+eng")

                text += page_text + " "
        except Exception as e:
            print(f"Error reading PDF: {e}")
        return text

    def get_relevant_words(self, text, top_n=10):
        text = text.lower()
        text = re.sub(r'[^0-9a-zA-Z\u00C0-\u017F\s]', ' ', text)
        tokens = [t for t in text.split() if len(t) > 2]

        if not tokens:
            return []

        stopwords = set([
            "yang","dan","atau","dari","dengan","pada","untuk","ini",
            "itu","di","ke","adalah","the","of","in","to","a","is","as","on"
        ])
        tokens = [t for t in tokens if t not in stopwords]

        if not tokens:
            return []

        dictionary = corpora.Dictionary([tokens])
        corpus = [dictionary.doc2bow(tokens)]

        tfidf = models.TfidfModel(corpus)
        tfidf_weights = tfidf[corpus[0]]

        if not tfidf_weights:
            from collections import Counter
            most_common = Counter(tokens).most_common(top_n)
            return [w for w, _ in most_common]

        sorted_words = sorted(tfidf_weights, key=lambda w: w[1], reverse=True)

        return [dictionary[id] for id, score in sorted_words[:top_n]]
    
    def background_analyze(self, book_id, pdf_path):
        book = Book.objects.get(id=book_id)
        book.analysis_status = "processing"
        book.save()
        text = self.extract_text_from_pdf(pdf_path, max_pages=25)
        top_words = self.get_relevant_words(text, top_n=10)
        book.relevant_words = top_words
        book.analysis_status = "done"
        book.save()

    def get(self, request, *args, **kwargs):
        book = self.get_object()
        pages_dir = os.path.join(settings.MEDIA_ROOT, 'books', 'pages', str(book.id))
        page_files = []
        if os.path.exists(pages_dir):
            page_files = sorted(os.listdir(pages_dir))
        paginator = Paginator(page_files, 1)
        if book.pages is None:
            book.pages = paginator.num_pages
        return render(request, self.template_name, {'book': book})

    def post(self, request, *args, **kwargs):
        book = self.get_object()
        
        view_name = request.POST.get('viewName')
        if view_name == 'analyze':
            pdf_path = book.file.path
            threading.Thread(target=self.background_analyze, args=(book.id, pdf_path)).start()
            return JsonResponse({"status": "started"})
        elif view_name == 'book_detail':
            if request.user.is_authenticated:
                if request.user in book.favorites.all():
                    book.favorites.remove(request.user)
                else:
                    book.favorites.add(request.user)
            return redirect(book.get_absolute_url())
        elif view_name == 'home':
            if request.user.is_authenticated:
                if request.user in book.favorites.all():
                    book.favorites.remove(request.user)
                else:
                    book.favorites.add(request.user)
            return redirect('home')
        
@require_GET
def check_analysis_status(request, pk):
    book = Book.objects.get(pk=pk)
    return JsonResponse({
        "status": getattr(book, "analysis_status", None),
        "words": book.relevant_words if getattr(book, "analysis_status", None) == "done" else []
    })
    
def preview_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    pages_dir = os.path.join(settings.MEDIA_ROOT, 'books', 'pages', str(book.id))
    page_files = []
    if os.path.exists(pages_dir):
        page_files = sorted(os.listdir(pages_dir))
    paginator = Paginator(page_files, 1)
    page_num = request.GET.get('page') or 1
    page_obj = paginator.get_page(page_num)
    page_urls = [os.path.join(settings.MEDIA_URL, 'books', 'pages', str(book.id), p) for p in page_obj]
    return render(request, 'book_preview.html', {'book': book, 'page_urls': page_urls, 'page_obj': page_obj})

class BookEditView(LoginRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    success_url = reverse_lazy('home')

class BookDeleteView(LoginRequiredMixin, DeleteView):
    model = Book
    template_name = 'confirm_delete.html'
    success_url = reverse_lazy('home')