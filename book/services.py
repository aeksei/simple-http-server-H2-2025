

from datetime import datetime


def get_datetime_now() -> datetime:
    """Получение текущей временной метки."""
    return datetime.now()


def get_category_or_none_by_slug(categories: list[dict], category_slug: str) -> dict | None:
    """

    :param categories:
    :param category_slug:
    :return:
    """
    for category in categories:
        if category["slug"] == category_slug:
            return category

    return None
