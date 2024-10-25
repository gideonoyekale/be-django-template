from functools import wraps
from rest_framework.response import Response
from rest_framework import status


def validate_permission(permissions):
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(self, *args, **kwargs):
            user = self.request.user
            if not user.is_authenticated:
                msg = "Authentication credentials were not provided."
                return Response({"detail": msg}, status=status.HTTP_401_UNAUTHORIZED)

            for permission in permissions:
                if not user.has_perm(permission):
                    msg = "You do not have permission to perform this action."
                    return Response({"detail": msg}, status=status.HTTP_403_FORBIDDEN)

            return view_func(self, *args, **kwargs)

        return _wrapped_view

    return decorator
