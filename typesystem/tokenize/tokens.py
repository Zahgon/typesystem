import typing

from typesystem.base import Position


class Token:
    def __init__(
        self, value: typing.Any, start_index: int, end_index: int, content: str = ""
    ) -> None:
        pass

    def _get_value(self) -> typing.Any:
        raise NotImplementedError  # pragma: nocover

    def _get_child_token(self, key: typing.Any) -> "Token":
        raise NotImplementedError  # pragma: nocover

    def _get_key_token(self, key: typing.Any) -> "Token":
        raise NotImplementedError  # pragma: nocover

    @property
    def string(self) -> str:
        pass

    @property
    def value(self) -> typing.Any:
        pass

    @property
    def start(self) -> Position:
        pass

    @property
    def end(self) -> Position:
        pass

    def lookup(self, index: list) -> "Token":
        pass

    def lookup_key(self, index: list) -> "Token":
        pass

    def _get_position(self, index: int) -> Position:
        pass

    def __repr__(self) -> str:
        pass

    def __eq__(self, other: typing.Any) -> bool:
        pass


class ScalarToken(Token):
    def __hash__(self) -> typing.Any:
        pass

    def _get_value(self) -> typing.Any:
        pass


class DictToken(Token):
    def __init__(self, *args: typing.Any, **kwargs: typing.Any) -> None:
        pass

    def _get_value(self) -> typing.Any:
        pass

    def _get_child_token(self, key: typing.Any) -> Token:
        pass

    def _get_key_token(self, key: typing.Any) -> Token:
        pass


class ListToken(Token):
    def _get_value(self) -> typing.Any:
        pass

    def _get_child_token(self, key: typing.Any) -> Token:
        pass
