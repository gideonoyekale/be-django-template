from django.utils.translation import gettext_lazy as _
from drf_standardized_errors.formatter import ExceptionFormatter
from drf_standardized_errors.types import ErrorResponse, ErrorType
from rest_framework import exceptions as rest_exceptions, status


ERROR_TYPE_MESSAGE_MAP = {
    ErrorType.VALIDATION_ERROR: _("Validation Error Occurred."),
    ErrorType.CLIENT_ERROR: _("Client Error Occurred."),
    ErrorType.SERVER_ERROR: _("Server Error Occurred."),
}


class APIExceptionFormatter(ExceptionFormatter):
    def format_error_response(self, error_response: ErrorResponse):
        return {
            "status": False,
            "type": error_response.type,
            "message": ERROR_TYPE_MESSAGE_MAP[error_response.type],
            "errors": error_response.errors,
        }


class FailedDependencyException(rest_exceptions.APIException):
    status_code = status.HTTP_424_FAILED_DEPENDENCY
    default_detail = _("Failed Dependency")
    default_code = "failed_dependency"


class PaymentRequiredException(rest_exceptions.APIException):
    status_code = status.HTTP_402_PAYMENT_REQUIRED
    default_detail = _("Payment Required")
    default_code = "payment_required"
