from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from .models import Book, UserProfile

def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html', {'books': books})

@staff_member_required
def user_profile(request):
    profiles = UserProfile.objects.select_related("user").prefetch_related("borrowed_books")
    return render(request, 'library/user_profile.html', {'profiles': profiles}) 