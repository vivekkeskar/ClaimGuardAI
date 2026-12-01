import json
import logging

from pydantic import ValidationError
from langchain_core.exceptions import OutputParserException
from backend.services.retry_service import invoke_with_retry

logger = logging.getLogger(__name__)


def invoke_structured(model, schema, prompt):

    schema_json = json.dumps(schema.model_json_schema())

    instruction = (
        "\nReturn a JSON object containing actual answer values."
        "\nDo not return the JSON schema itself."
        "\nDo not return markdown or code fences."
        "\nFollow this schema:\n" + schema_json
    )

    try:
        structured = model.with_structured_output(
            schema,
            method="json_schema"
        )

        return invoke_with_retry(
            structured,
            prompt + instruction
        )

    except (OutputParserException, ValidationError):

        logger.warning(
            "Structured output parsing failed for %s. "
            "Attempting JSON mode fallback.",
            schema.__name__
        )

        fallback = model.with_structured_output(
            schema,
            method="json_mode"
        )

        return invoke_with_retry(
            fallback,
            prompt + instruction
        )
