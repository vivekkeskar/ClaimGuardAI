from unittest.mock import Mock
import pytest

from pydantic import BaseModel
from langchain_core.exceptions import OutputParserException
from backend.services.structured_output import invoke_structured


class SampleSchema(BaseModel):
    answer: str


def test_valid_structured_output():
    model = Mock()
    primary = Mock()

    model.with_structured_output.return_value = primary
    primary.invoke.return_value = SampleSchema(answer="valid")

    result = invoke_structured(model, SampleSchema, "Test")

    assert result.answer == "valid"
    assert model.with_structured_output.call_count == 1


def test_parsing_failure_fallback():
    model = Mock()
    primary = Mock()
    fallback = Mock()

    model.with_structured_output.side_effect = [
        primary, fallback
    ]

    primary.invoke.side_effect = OutputParserException(
        "Invalid JSON response"
    )

    fallback.invoke.return_value = SampleSchema(
        answer="recovered"
    )

    result = invoke_structured(model, SampleSchema, "Test")

    assert result.answer == "recovered"
    assert model.with_structured_output.call_count == 2

    assert (
        model.with_structured_output.call_args.kwargs["method"]
        == "json_mode"
    )


def test_both_parsers_fail():
    model = Mock()
    parser = Mock()

    model.with_structured_output.return_value = parser

    parser.invoke.side_effect = OutputParserException(
        "Invalid response"
    )

    with pytest.raises(OutputParserException):
        invoke_structured(model, SampleSchema, "Test")

    assert model.with_structured_output.call_count == 2
