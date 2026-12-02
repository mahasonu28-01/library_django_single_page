from django.contrib import admin
from django.urls import path
from books import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("delete/<int:book_id>/", views.delete_book, name="delete_book"),
]
