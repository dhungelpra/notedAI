import logging
from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin  # ensures compatibility

# Separate logger for errors
error_logger = logging.getLogger('core.middleware.errors')

class ExceptionHandlingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        # Called before the view
        return None  # Continue processing

    def process_exception(self, request, exception):
        # Log the full traceback to the error log
        error_logger.exception(
            f"Unhandled exception for request {request.path}: {exception}"
        )

        # Return JSON response
        return JsonResponse(
            {
                "processresult": False,
                "error": "Internal Server Error. Please try again."
            },
            status=500
        )
