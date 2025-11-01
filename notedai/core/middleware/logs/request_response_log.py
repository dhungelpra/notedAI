import time
import json
import logging
import os

logger = logging.getLogger('core.middleware')

class RequestResponseLoggingMiddleware:
    """
    Logs API request & response to file
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        # Request body
        try:
            body = request.body.decode('utf-8')
            if body:
                try:
                    body = json.loads(body)
                except Exception:
                    pass
            else:
                body = None
        except Exception:
            body = None

        logger.info(f"REQUEST: {request.method} {request.get_full_path()} BODY: {body}")

        # Process response
        response = self.get_response(request)
        duration = time.time() - start_time

        try:
            content = response.content.decode('utf-8')
            try:
                content = json.loads(content)
            except Exception:
                pass
        except Exception:
            content = None

        logger.info(
            f"RESPONSE: {request.method} {request.get_full_path()} "
            f"STATUS: {response.status_code} DURATION: {duration:.2f}s BODY: {content}"
        )

        return response
