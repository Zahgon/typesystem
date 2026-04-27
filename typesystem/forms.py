try:
    import jinja2
    import markupsafe
except ImportError:  # pragma: no cover
    jinja2 = None  # type: ignore

import typing

from typesystem.fields import Boolean, Choice, Field, Object, String
from typesystem.schemas import Schema


class Form:
    # Does not include "checkbox", "radio", "file", "image", "reset", "submit", "button"
    FORMAT_TO_INPUTTYPE = {
        "color": "color",
        "datetime": "datetime-local",
        "date": "date",
        "email": "email",
        "hidden": "hidden",
        "month": "month",
        "number": "number",
        "password": "password",
        "range": "range",
        "search": "search",
        "tel": "tel",
        "text": "text",
        "time": "time",
        "url": "url",
        "week": "week",
    }

    def __init__(
        self,
        *,
        env: "jinja2.Environment",
        schema: Schema,
        values: typing.Dict[str, typing.Any] = None,
    ) -> None:
        pass

    def validate(self, data: dict = None) -> None:
        pass

    @property
    def is_valid(self) -> bool:
        pass

    @property
    def validated_data(self) -> typing.Any:
        pass

    def render_fields(self) -> str:
        pass

    def render_field(
        self,
        *,
        field_name: str,
        field: Field,
        value: typing.Any = None,
        error: str = None,
    ) -> str:
        pass

    def template_for_field(self, field: Field) -> str:
        pass

    def input_type_for_field(self, field: Field) -> str:
        pass

    def __str__(self) -> str:
        pass

    def __html__(self) -> "markupsafe.Markup":
        pass


class Jinja2Forms:
    def __init__(self, *, directory: str = None, package: str = None) -> None:
        pass

    def load_template_env(
        self, *, directory: str = None, package: str = None
    ) -> "jinja2.Environment":
        pass

    def create_form(
        self, schema: Schema, values: typing.Dict[str, typing.Any] = None
    ) -> Form:
        pass
