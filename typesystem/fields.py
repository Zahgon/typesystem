import decimal
import re
import typing
from math import isfinite

from typesystem import formats
from typesystem.base import Message, ValidationError, ValidationResult
from typesystem.unique import Uniqueness

NO_DEFAULT = object()

FORMATS = {
    "date": formats.DateFormat(),
    "time": formats.TimeFormat(),
    "datetime": formats.DateTimeFormat(),
    "uuid": formats.UUIDFormat(),
    "email": formats.EmailFormat(),
    "ipaddress": formats.IPAddressFormat(),
    "url": formats.URLFormat(),
}


class Field:
    errors: typing.Dict[str, str] = {}

    def __init__(
        self,
        *,
        title: str = "",
        description: str = "",
        default: typing.Any = NO_DEFAULT,
        allow_null: bool = False,
        read_only: bool = False,
    ):
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        raise NotImplementedError()  # pragma: no cover

    def validate_or_error(self, value: typing.Any) -> ValidationResult:
        pass

    def serialize(self, obj: typing.Any) -> typing.Any:
        pass

    def has_default(self) -> bool:
        pass

    def get_default_value(self) -> typing.Any:
        pass

    def validation_error(self, code: str) -> ValidationError:
        pass

    def get_error_text(self, code: str) -> str:
        pass

    def __or__(self, other: "Field") -> "Union":
        pass


class String(Field):
    errors = {
        "type": "Must be a string.",
        "null": "May not be null.",
        "blank": "Must not be blank.",
        "max_length": "Must have no more than {max_length} characters.",
        "min_length": "Must have at least {min_length} characters.",
        "pattern": "Must match the pattern /{pattern}/.",
        "format": "Must be a valid {format}.",
    }

    def __init__(
        self,
        *,
        allow_blank: bool = False,
        trim_whitespace: bool = True,
        max_length: int = None,
        min_length: int = None,
        pattern: typing.Union[str, typing.Pattern] = None,
        format: str = None,
        coerce_types: bool = True,
        **kwargs: typing.Any,
    ) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass

    def serialize(self, obj: typing.Any) -> typing.Any:
        pass


class Number(Field):
    numeric_type: typing.Optional[type] = None
    errors = {
        "type": "Must be a number.",
        "null": "May not be null.",
        "integer": "Must be an integer.",
        "finite": "Must be finite.",
        "minimum": "Must be greater than or equal to {minimum}.",
        "exclusive_minimum": "Must be greater than {exclusive_minimum}.",
        "maximum": "Must be less than or equal to {maximum}.",
        "exclusive_maximum": "Must be less than {exclusive_maximum}.",
        "multiple_of": "Must be a multiple of {multiple_of}.",
    }

    def __init__(
        self,
        *,
        minimum: typing.Union[int, float, decimal.Decimal] = None,
        maximum: typing.Union[int, float, decimal.Decimal] = None,
        exclusive_minimum: typing.Union[int, float, decimal.Decimal] = None,
        exclusive_maximum: typing.Union[int, float, decimal.Decimal] = None,
        precision: str = None,
        multiple_of: typing.Union[int, float, decimal.Decimal] = None,
        coerce_types: bool = True,
        **kwargs: typing.Any,
    ):
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class Integer(Number):
    numeric_type = int


class Float(Number):
    numeric_type = float


class Decimal(Number):
    numeric_type = decimal.Decimal

    def serialize(self, obj: typing.Any) -> typing.Any:
        pass


class Boolean(Field):
    errors = {"type": "Must be a boolean.", "null": "May not be null."}
    coerce_values = {
        "true": True,
        "false": False,
        "on": True,
        "off": False,
        "1": True,
        "0": False,
        "": False,
        1: True,
        0: False,
    }
    coerce_null_values = {"", "null", "none"}

    def __init__(self, *, coerce_types: bool = True, **kwargs: typing.Any) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class Choice(Field):
    errors = {
        "null": "May not be null.",
        "required": "This field is required.",
        "choice": "Not a valid choice.",
    }

    def __init__(
        self,
        *,
        choices: typing.Sequence[typing.Union[str, typing.Tuple[str, str]]] = None,
        coerce_types: bool = True,
        **kwargs: typing.Any,
    ) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class Object(Field):
    errors = {
        "type": "Must be an object.",
        "null": "May not be null.",
        "invalid_key": "All object keys must be strings.",
        "required": "This field is required.",
        "invalid_property": "Invalid property name.",
        "empty": "Must not be empty.",
        "max_properties": "Must have no more than {max_properties} properties.",
        "min_properties": "Must have at least {min_properties} properties.",
    }

    def __init__(
        self,
        *,
        properties: typing.Dict[str, Field] = None,
        pattern_properties: typing.Dict[str, Field] = None,
        additional_properties: typing.Union[bool, None, Field] = True,
        property_names: Field = None,
        min_properties: int = None,
        max_properties: int = None,
        required: typing.Sequence[str] = None,
        **kwargs: typing.Any,
    ) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class Array(Field):
    errors = {
        "type": "Must be an array.",
        "null": "May not be null.",
        "empty": "Must not be empty.",
        "exact_items": "Must have {min_items} items.",
        "min_items": "Must have at least {min_items} items.",
        "max_items": "Must have no more than {max_items} items.",
        "additional_items": "May not contain additional items.",
        "unique_items": "Items must be unique.",
    }

    def __init__(
        self,
        items: typing.Union[Field, typing.Sequence[Field]] = None,
        additional_items: typing.Union[Field, bool] = False,
        min_items: int = None,
        max_items: int = None,
        exact_items: int = None,
        unique_items: bool = False,
        **kwargs: typing.Any,
    ) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass

    def serialize(self, obj: typing.Any) -> typing.Any:
        pass


class Text(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class Date(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class Time(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class DateTime(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class Union(Field):
    errors = {"null": "May not be null.", "union": "Did not match any valid type."}

    def __init__(self, any_of: typing.List[Field], **kwargs: typing.Any):
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class Any(Field):
    """
    Always matches.
    """

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class Const(Field):
    """
    Only ever matches the given given value.
    """

    errors = {"only_null": "Must be null.", "const": "Must be the value '{const}'."}

    def __init__(self, const: typing.Any, **kwargs: typing.Any):
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class UUID(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class Email(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class Password(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class IPAddress(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass


class URL(String):
    def __init__(self, **kwargs: typing.Any) -> None:
        pass
