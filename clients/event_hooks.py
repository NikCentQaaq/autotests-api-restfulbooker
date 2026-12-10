import allure
from httpx import Request, Response

from tools.logger import get_logger
from tools.curl import make_curl_from_request


logger = get_logger('HTTP_CLIENT')


def curl_event_hook(request: Request):
    """Прикрепляет cURL-команду к отчёту Allure."""

    curl_command = make_curl_from_request(request)

    allure.attach(
        curl_command,
        'cURL-команда',
        allure.attachment_type.TEXT
    )


def log_request_event_hook(request: Request):
    """Логирует информацию об отправленном HTTP-запросе."""

    logger.info(f'Отправляем запрос {request.method}  {request.url}')


def log_response_event_hook(response: Response):
    """Логирует информацию о полученном HTTP-ответе."""

    logger.info(
        f"Получен ответ {response.status_code} {response.reason_phrase}  {response.url}"
    )