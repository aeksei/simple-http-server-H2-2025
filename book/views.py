from datetime import datetime

from django.http import HttpRequest, HttpResponse

def get_now_datetime(request: HttpRequest) -> HttpResponse:
    """Функция-обработчик для получения текущего времени."""
    now = datetime.now()

    return HttpResponse(now)
