import datetime
import ipaddress
import re
import typing
import uuid
from urllib.parse import urlparse

from typesystem.base import ValidationError

DATE_REGEX = re.compile(r"(?P<year>\d{4})-(?P<month>\d{1,2})-(?P<day>\d{1,2})$")

TIME_REGEX = re.compile(
    r"(?P<hour>\d{1,2}):(?P<minute>\d{1,2})"
    r"(?::(?P<second>\d{1,2})(?:\.(?P<microsecond>\d{1,6})\d{0,6})?)?"
)

DATETIME_REGEX = re.compile(
    r"(?P<year>\d{4})-(?P<month>\d{1,2})-(?P<day>\d{1,2})"
    r"[T ](?P<hour>\d{1,2}):(?P<minute>\d{1,2})"
    r"(?::(?P<second>\d{1,2})(?:\.(?P<microsecond>\d{1,6})\d{0,6})?)?"
    r"(?P<tzinfo>Z|[+-]\d{2}(?::?\d{2})?)?$"
)

UUID_REGEX = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}"
)

EMAIL_REGEX = re.compile(
    r"(^[-!#$%&'*+/=?^_`{}|~0-9A-Z]+(\.[-!#$%&'*+/=?^_`{}|~0-9A-Z]+)*"
    r'|^"([\001-\010\013\014\016-\037!#-\[\]-\177]|\\[\001-\011\013\014\016-\177])*'
    r")@(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,63}(?<!-)\.?$",
    re.IGNORECASE,
)

IPV4_REGEX = re.compile(
    r"(?:0|25[0-5]|2[0-4]\d|1\d?\d?|[1-9]\d?)"
    r"(?:\.(?:0|25[0-5]|2[0-4]\d|1\d?\d?|[1-9]\d?)){3}"
)

IPV6_REGEX = re.compile(r"(?:[a-f0-9]{1,4}:){7}[a-f0-9]{1,4}")


class BaseFormat:
    errors: typing.Dict[str, str] = {}

    def validation_error(self, code: str) -> ValidationError:
        pass

    def is_native_type(self, value: typing.Any) -> bool:
        raise NotImplementedError()  # pragma: no cover

    def validate(self, value: typing.Any) -> typing.Union[typing.Any, ValidationError]:
        raise NotImplementedError()  # pragma: no cover

    def serialize(self, obj: typing.Any) -> typing.Optional[str]:
        raise NotImplementedError()  # pragma: no cover


class DateFormat(BaseFormat):
    errors = {
        "format": "Must be a valid date format.",
        "invalid": "Must be a real date.",
    }

    def is_native_type(self, value: typing.Any) -> bool:
        pass

    def validate(self, value: typing.Any) -> datetime.date:
        pass

    def serialize(self, obj: typing.Optional[datetime.date]) -> typing.Optional[str]:
        pass


class TimeFormat(BaseFormat):
    errors = {
        "format": "Must be a valid time format.",
        "invalid": "Must be a real time.",
    }

    def is_native_type(self, value: typing.Any) -> bool:
        pass

    def validate(self, value: typing.Any) -> datetime.time:
        pass

    def serialize(self, obj: typing.Optional[datetime.time]) -> typing.Optional[str]:
        pass


class DateTimeFormat(BaseFormat):
    errors = {
        "format": "Must be a valid datetime format.",
        "invalid": "Must be a real datetime.",
    }

    def is_native_type(self, value: typing.Any) -> bool:
        pass

    def validate(self, value: typing.Any) -> datetime.datetime:
        pass

    def serialize(
        self, obj: typing.Optional[datetime.datetime]
    ) -> typing.Optional[str]:
        pass


class UUIDFormat(BaseFormat):
    errors = {"format": "Must be a valid UUID format."}

    def is_native_type(self, value: typing.Any) -> bool:
        pass

    def validate(self, value: typing.Any) -> uuid.UUID:
        pass

    def serialize(self, obj: typing.Optional[uuid.UUID]) -> typing.Optional[str]:
        pass


class EmailFormat(BaseFormat):
    errors = {"format": "Must be a valid email format."}

    def is_native_type(self, value: typing.Any) -> bool:
        pass

    def validate(self, value: str) -> str:
        pass

    def serialize(self, obj: typing.Optional[str]) -> typing.Optional[str]:
        pass


class IPAddressFormat(BaseFormat):
    errors = {
        "format": "Must be a valid IP format.",
        "invalid": "Must be a real IP.",
    }

    def is_native_type(self, value: typing.Any) -> bool:
        pass

    def validate(
        self, value: typing.Any
    ) -> typing.Union[ipaddress.IPv4Address, ipaddress.IPv6Address]:
        pass

    def serialize(
        self, obj: typing.Union[ipaddress.IPv4Address, ipaddress.IPv6Address, None]
    ) -> typing.Optional[str]:
        pass


class URLFormat(BaseFormat):
    errors = {"invalid": "Must be a real URL."}

    def is_native_type(self, value: typing.Any) -> bool:
        pass

    def validate(self, value: typing.Any) -> str:
        pass

    def serialize(self, obj: typing.Optional[str]) -> typing.Optional[str]:
        pass
