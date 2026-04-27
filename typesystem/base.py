import typing
from collections.abc import Mapping


class Position:
    def __init__(self, line_no: int, column_no: int, char_index: int):
        pass

    def __eq__(self, other: typing.Any) -> bool:
        pass

    def __repr__(self) -> str:
        pass


class Message:
    """
    An individual error message, within a ValidationError.
    """

    def __init__(
        self,
        *,
        text: str,
        code: str = None,
        key: typing.Union[int, str] = None,
        index: typing.List[typing.Union[int, str]] = None,
        position: Position = None,
        start_position: Position = None,
        end_position: Position = None,
    ):
        pass

    def __eq__(self, other: typing.Any) -> bool:
        pass

    def __hash__(self) -> int:
        pass

    def __repr__(self) -> str:
        pass


class BaseError(Mapping, Exception):
    """
    A validation or parse error, containing one or more error messages.
    Error information is accessible either by accessing as a dict-like object,
    eg. `dict(error)` or by returning the list of messages with `error.messages()`.

    ValidationError is either raised, in the `validate()` usage:

    value = MySchema.validate(data)

    Or returned in the `validate_or_error()` usage:

    value, error = MySchema.validate_or_error(data)
    """

    def __init__(
        self,
        *,
        text: str = None,
        code: str = None,
        key: typing.Union[int, str] = None,
        position: Position = None,
        messages: typing.List[Message] = None,
    ):
        pass

    def messages(
        self, *, add_prefix: typing.Union[str, int] = None
    ) -> typing.List[Message]:
        pass

    def __iter__(self) -> typing.Iterator:
        pass

    def __len__(self) -> int:
        pass

    def __getitem__(self, key: typing.Any) -> typing.Union[str, dict]:
        pass

    def __eq__(self, other: typing.Any) -> bool:
        pass

    def __hash__(self) -> int:
        pass

    def __repr__(self) -> str:
        pass

    def __str__(self) -> str:
        pass


class ParseError(BaseError):
    """
    Raised by `typesystem.tokenize_json()` and `typesystem.tokenize_yaml()`.
    """


class ValidationError(BaseError):
    """
    Raised by `.validate()` or returned by `.validate_or_error()`.
    """


class ValidationResult:
    """
    A pair providing the validated data or validation error.
    Typically unpacked like so:

    value, error = MySchema.validate_or_error(data)
    """

    def __init__(
        self, *, value: typing.Any = None, error: ValidationError = None
    ) -> None:
        pass

    def __iter__(self) -> typing.Iterator:
        pass

    def __bool__(self) -> bool:
        pass

    def __repr__(self) -> str:
        pass
