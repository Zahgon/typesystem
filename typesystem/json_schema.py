"""
Provides 'typesystem.from_json_schema()' and 'typesystem.to_json_schema()'.
"""
import re
import typing

from typesystem.composites import AllOf, IfThenElse, NeverMatch, Not, OneOf
from typesystem.fields import (
    NO_DEFAULT,
    Any,
    Array,
    Boolean,
    Choice,
    Const,
    Decimal,
    Field,
    Float,
    Integer,
    Number,
    Object,
    String,
    Union,
)
from typesystem.schemas import Definitions, Reference, Schema

TYPE_CONSTRAINTS = {
    "additionalItems",
    "additionalProperties",
    "boolean_schema",
    "contains",
    "dependencies",
    "exclusiveMaximum",
    "exclusiveMinimum",
    "items",
    "maxItems",
    "maxLength",
    "maxProperties",
    "maximum",
    "minItems",
    "minLength",
    "minProperties",
    "minimum",
    "multipleOf",
    "pattern",
    "patternProperties",
    "properties",
    "propertyNames",
    "required",
    "type",
    "uniqueItems",
}


definitions = Definitions()

JSONSchema = (
    Object(
        properties={
            "$ref": String(),
            "type": String() | Array(items=String()),
            "enum": Array(unique_items=True, min_items=1),
            "definitions": Object(
                additional_properties=Reference("JSONSchema", definitions=definitions)
            ),
            # String
            "minLength": Integer(minimum=0),
            "maxLength": Integer(minimum=0),
            "pattern": String(format="regex"),
            "format": String(),
            # Numeric
            "minimum": Number(),
            "maximum": Number(),
            "exclusiveMinimum": Number(),
            "exclusiveMaximum": Number(),
            "multipleOf": Number(exclusive_minimum=0),
            # Object
            "properties": Object(
                additional_properties=Reference("JSONSchema", definitions=definitions)
            ),
            "minProperties": Integer(minimum=0),
            "maxProperties": Integer(minimum=0),
            "patternProperties": Object(
                additional_properties=Reference("JSONSchema", definitions=definitions)
            ),
            "additionalProperties": (
                Reference("JSONSchema", definitions=definitions) | Boolean()
            ),
            "required": Array(items=String(), unique_items=True),
            # Array
            "items": (
                Reference("JSONSchema", definitions=definitions)
                | Array(
                    items=Reference("JSONSchema", definitions=definitions), min_items=1
                )
            ),
            "additionalItems": (
                Reference("JSONSchema", definitions=definitions) | Boolean()
            ),
            "minItems": Integer(minimum=0),
            "maxItems": Integer(minimum=0),
            "uniqueItems": Boolean(),
        }
    )
    | Boolean()
)

definitions["JSONSchema"] = JSONSchema


def from_json_schema(
    data: typing.Union[bool, dict], definitions: Definitions = None
) -> Field:
    pass


def type_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def get_valid_types(data: dict) -> typing.Tuple[typing.Set[str], bool]:
    pass


def from_json_schema_type(
    data: dict, type_string: str, allow_null: bool, definitions: Definitions
) -> Field:
    pass


def ref_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def enum_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def const_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def all_of_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def any_of_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def one_of_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def not_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def if_then_else_from_json_schema(data: dict, definitions: Definitions) -> Field:
    pass


def to_json_schema(
    arg: typing.Union[Field, Definitions], _definitions: dict = None
) -> typing.Union[bool, dict]:

    pass


def get_standard_properties(field: Field) -> dict:
    pass
