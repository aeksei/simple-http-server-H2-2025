from datetime import datetime

from django.http import HttpRequest, HttpResponse, JsonResponse

from book.models import BOOKS

def get_now_datetime(request: HttpRequest) -> HttpResponse:
    """Функция-обработчик для получения текущего времени."""
    now = datetime.now()

    return HttpResponse(now)


def get_book_list(request: HttpRequest) -> HttpResponse:
    """Получить список книг."""
    books_list = BOOKS
    return JsonResponse(books_list, safe=False, json_dumps_params={"ensure_ascii": False})


def get_json_datetime_now(request: HttpRequest) -> HttpResponse:
    now = datetime.now()
    data = {
        "now": str(now),
        "now_iso_format": now.isoformat()
    }
    return JsonResponse(data)
