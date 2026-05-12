from django.urls import path

from book_api import views


urlpatterns = [
    path("datetime/now/", views.get_json_datetime_now),
    path("books/", views.get_book_list),
    path("books/<int:book_id>/", views.get_book_detail),
    path("category/<slug:category_slug>/books/", views.get_category_books)
]
