import typing
from collections.abc import MutableMapping

from typesystem.base import ValidationError
from typesystem.fields import Field, Message


class Schema(Field):
    errors = {
        "type": "Must be an object.",
        "null": "May not be null.",
        "invalid_key": "All object keys must be strings.",
        "required": "This field is required.",
    }

    def __init__(
        self,
        fields: typing.Dict[str, Field],
        **kwargs: typing.Any,
    ) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass

    def serialize(
        self, obj: typing.Any
    ) -> typing.Optional[typing.Dict[str, typing.Any]]:
        pass


class Definitions(MutableMapping):
    def __init__(self, *args: typing.Any, **kwargs: typing.Any) -> None:
        pass

    def __getitem__(self, key: typing.Any) -> typing.Any:
        pass

    def __iter__(self) -> typing.Iterator[typing.Any]:
        pass

    def __len__(self) -> int:
        pass

    def __setitem__(self, key: typing.Any, value: typing.Any) -> None:
        pass

    def __delitem__(self, key: typing.Any) -> None:
        pass


class Reference(Field):
    errors = {"null": "May not be null."}

    def __init__(
        self,
        to: str,
        definitions: Definitions,
        **kwargs: typing.Any,
    ) -> None:
        pass

    @property
    def target(self) -> typing.Any:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass

    def serialize(self, obj: typing.Any) -> typing.Any:
        pass
