from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import BookForm
from .models import Book

def home(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Book added successfully.")
            return redirect("home")
    else:
        form = BookForm()

    query = request.GET.get("q", "").strip()
    books = Book.objects.all()
    if query:
        books = books.filter(
            Q(title__icontains=query) |
            Q(author__icontains=query) |
            Q(isbn__icontains=query)
        )

    return render(request, "books/home.html", {
        "form": form,
        "books": books,
        "query": query,
        "total_books": Book.objects.count(),
    })

def delete_book(request, book_id):
    if request.method == "POST":
        book = get_object_or_404(Book, pk=book_id)
        book.delete()
        messages.success(request, "Book deleted.")
    return redirect("home")
