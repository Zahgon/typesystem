# The following fields are required for complete JSON schema support,
# but are undocumented as we don't recommend using them directly.
import typing

from typesystem.fields import Any, Field


class NeverMatch(Field):
    """
    Doesn't ever match.
    """

    errors = {"never": "This never validates."}

    def __init__(self, **kwargs: typing.Any) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        raise self.validation_error("never")


class OneOf(Field):
    """
    Must match exactly one of the sub-items.

    You'll almost always want to just use `Union` instead of this, which is an
    "anyOf" test.
    """

    errors = {
        "no_match": "Did not match any valid type.",
        "multiple_matches": "Matched more than one type.",
    }

    def __init__(self, one_of: typing.List[Field], **kwargs: typing.Any) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class AllOf(Field):
    """
    Must match all of the sub-items.

    You should instead consolidate into a single type, or use
    schema inheritence instead of this.
    """

    def __init__(self, all_of: typing.List[Field], **kwargs: typing.Any) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class Not(Field):
    """
    Must match all of the sub-items.

    You should use custom validation instead.
    """

    errors = {"negated": "Must not match."}

    def __init__(self, negated: Field, **kwargs: typing.Any) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass


class IfThenElse(Field):
    """
    Conditional sub-item matching.

    You should use custom validation instead.
    """

    def __init__(
        self,
        if_clause: Field,
        then_clause: Field = None,
        else_clause: Field = None,
        **kwargs: typing.Any
    ) -> None:
        pass

    def validate(self, value: typing.Any) -> typing.Any:
        pass
