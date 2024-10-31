from django.utils.translation import gettext_lazy as _
from drf_standardized_errors.formatter import ExceptionFormatter
from drf_standardized_errors.types import ErrorResponse
from rest_framework import exceptions as rest_exceptions, status


class APIExceptionFormatter(ExceptionFormatter):
    def format_error_response(self, error_response: ErrorResponse):
        error = error_response.errors[0]
        if (
            error_response.type == "validation_error"
            and error.attr != "non_field_errors"
            and error.attr is not None
        ):
            error_message = f"{error.attr}: {error.detail}"
        else:
            error_message = error.detail
        return {
            "status": False,
            "error_code": error.code,
            "message": error_message,
            "data": None,
        }


class FailedDependencyException(rest_exceptions.APIException):
    status_code = status.HTTP_424_FAILED_DEPENDENCY
    default_detail = _("Failed Dependency")
    default_code = "failed_dependency"


class PaymentRequiredException(rest_exceptions.APIException):
    status_code = status.HTTP_402_PAYMENT_REQUIRED
    default_detail = _("Payment Required")
    default_code = "payment_required"
