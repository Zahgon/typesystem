import typing


class Uniqueness:
    """
    A set-like class that tests for uniqueness of primitive types.
    Ensures the `True` and `False` are treated as distinct from `1` and `0`,
    and coerces non-hashable instances that cannot be added to sets,
    into hashable representations that can.
    """

    TRUE = object()
    FALSE = object()

    def __init__(self, items: list = None) -> None:
        pass

    def __contains__(self, item: typing.Any) -> bool:
        pass

    def add(self, item: typing.Any) -> None:
        pass

    def make_hashable(self, element: typing.Any) -> typing.Any:
        pass
