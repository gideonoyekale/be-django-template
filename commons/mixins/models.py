import uuid

from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class UUIDPrimaryKeyModelMixin(models.Model):
    id = models.UUIDField(
        primary_key=True, 
        default=uuid.uuid4, 
        editable=False
    )

    class Meta:
        abstract = True


class DateHistoryModelMixin(models.Model):
    created_datetime = models.DateTimeField(
        verbose_name=_('Created datetime'),
        auto_now_add=True,
        help_text=_("datetime of object creation")
    )
    updated_datetime = models.DateTimeField(
        verbose_name=_('Updated datetime'),
        auto_now=True,
        help_text=_("datetime of object update")
    )

    class Meta:
        abstract = True


class UserHistoryModelMixin(models.Model):
    created_by = models.ForeignKey(
        verbose_name=_('Created by'),
        on_delete=models.SET_NULL,
        related_name="%(app_label)s_%(class)s_created_by",
        to=settings.AUTH_USER_MODEL,
        null=False,
        help_text=_("User who created the object")
    )
    updated_by = models.ForeignKey(
        verbose_name=_('Updated by'),
        on_delete=models.SET_NULL,
        related_name="%(app_label)s_%(class)s_updated_by",
        to=settings.AUTH_USER_MODEL,
        null=True,
        help_text=_("User who updated the object")
    )

    class Meta:
        abstract = True