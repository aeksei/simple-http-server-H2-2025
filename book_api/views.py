from django.http import HttpRequest, HttpResponse, JsonResponse, Http404


from book import services
from book.models import BOOKS, CATEGORIES


def get_book_list(request: HttpRequest) -> HttpResponse:
    """Получить список книг."""
    books_list = BOOKS
    return JsonResponse(books_list, safe=False, json_dumps_params={"ensure_ascii": False})


def get_book_detail(request: HttpRequest, book_id: int) -> HttpResponse:
    """Получить книгу по ID."""
    for book in BOOKS:
        if book["id"] == book_id:
            return JsonResponse(book, json_dumps_params={"ensure_ascii": False})

    raise Http404


def get_category_books(request: HttpRequest, category_slug: str) -> HttpResponse:
    """Получение всех указанной категории.

    1. Запрашиваемая категория может быть / может не быть
    2. А какие книги лежат в этой категории.
    3. Отдать HttpResponse
    """
    category = services.get_category_or_none_by_slug(CATEGORIES, category_slug)
    if not category:
        raise Http404

    books = [book for book in BOOKS if book["category"] == category_slug]
    return JsonResponse(books, safe=False, json_dumps_params={"ensure_ascii": False})


def get_json_datetime_now(request: HttpRequest) -> HttpResponse:
    now = services.get_datetime_now()
    data = {
        "now": str(now),
        "now_iso_format": now.isoformat()
    }
    return JsonResponse(data)
