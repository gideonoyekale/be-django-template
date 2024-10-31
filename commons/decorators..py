import logging

from typing import Iterable
from functools import wraps

from rest_framework import exceptions as rest_exceptions

LOGGER = logging.getLogger(__name__)


def validate_permissions(permissions: Iterable[str] = None, groups: Iterable[str] = None):
    """
    A decorator that checks if the user has all required permissions and groups.

    Args:
        permissions (Iterable[str], optional): permission names. Defaults to None.
        groups (Iterable[str], optional): group names. Defaults to None.
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(self, request, *args, **kwargs):
            if not any([permissions, groups]):
                LOGGER.error("No permissions or groups specified in decorator.")
                raise rest_exceptions.APIException("Internal Server Error")
            
            # check if user is authenticated
            if not request.user.is_authenticated:
                LOGGER.error("User is not authenticated.")
                raise rest_exceptions.NotAuthenticated(
                    "Authentication credentials were not provided."
                )
            
            # Check if the user belongs to any required groups
            if groups and not request.user.groups.filter(name__in=groups).exists():
                LOGGER.error("User does not belong to any of the required groups.")
                raise rest_exceptions.PermissionDenied(
                    "Inadequate permission to access this resource. Please contact your administrator."
                )
            
            # Check if the user has all required permissions
            if permissions and not request.user.has_perms(permissions):
                LOGGER.error("User does not have all required permissions.")
                raise rest_exceptions.PermissionDenied(
                    "Inadequate permission to access this resource. Please contact your administrator."
                )
            return view_func(self, request, *args, **kwargs)

        return _wrapped_view

    return decorator