from django import forms
from .models import Book

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ["title", "author", "isbn", "quantity"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Enter book title"}),
            "author": forms.TextInput(attrs={"placeholder": "Enter author name"}),
            "isbn": forms.TextInput(attrs={"placeholder": "Enter ISBN"}),
            "quantity": forms.NumberInput(attrs={"min": "0", "placeholder": "1"}),
        }
