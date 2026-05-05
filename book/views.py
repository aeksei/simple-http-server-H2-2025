from django.http import HttpRequest, HttpResponse

from book import services


def get_now_datetime(request: HttpRequest) -> HttpResponse:
    """Функция-обработчик для получения текущего времени."""
    now = services.get_datetime_now()

    return HttpResponse(now)
