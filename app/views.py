from django.shortcuts import render, redirect, get_object_or_404
from .models import app

def home(request):
    return render (request, 'home.html')

def index(request):
    if request.method == "POST":
        book_name_id = request.POST.get('book_name_id')
        book_name = request.POST.get('book_name')
        author = request.POST.get('author')
        
        if book_name_id and book_name and author:
            app.objects.create(
                book_name_id=book_name_id,
                book_name=book_name,
                author=author
            )
            return redirect('/books/')
            
    books = app.objects.all()
    return render(request, 'index.html', {'books' : books })
def delete_book(request, id):
    book = get_object_or_404(app, id=id)
    book.delete()
    return redirect('/')

def student(request):
    return render (request, 'student.html')
