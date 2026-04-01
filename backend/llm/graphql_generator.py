import re
import logging

from graphql import parse, validate
from schema.schema import schema as strawberry_schema
from .ollama_client import chat
from .prompt_templates import (
    QUERY_GENERATION_SYSTEM,
    QUERY_GENERATION_USER,
    QUERY_GENERATION_RETRY,
)

logger = logging.getLogger(__name__)

# Get the underlying graphql-core schema for validation
_graphql_schema = strawberry_schema._schema


def _extract_query(text: str) -> str:
    """Extract a GraphQL query from LLM output, stripping markdown fences if present."""
    # Try to extract from code fences
    match = re.search(r"```(?:graphql)?\s*([\s\S]*?)```", text)
    if match:
        return match.group(1).strip()
    # Otherwise strip whitespace and return as-is
    return text.strip()


def _validate_query(query_string: str) -> list[str]:
    """Parse and validate a GraphQL query against the schema. Returns list of error messages."""
    errors = []
    try:
        document = parse(query_string)
    except Exception as e:
        return [f"Syntax error: {e}"]

    validation_errors = validate(_graphql_schema, document)
    for err in validation_errors:
        errors.append(str(err))
    return errors


async def generate_graphql_query(question: str, schema_sdl: str) -> tuple[str, list[str]]:
    """Generate a GraphQL query from a natural language question.

    Returns (query_string, errors). If errors is empty, the query is valid.
    """
    system_prompt = QUERY_GENERATION_SYSTEM.format(schema_sdl=schema_sdl)

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": QUERY_GENERATION_USER.format(question=question)},
    ]

    # First attempt
    raw_response = await chat(messages)
    query_string = _extract_query(raw_response)
    errors = _validate_query(query_string)

    if not errors:
        return query_string, []

    # Retry once with error feedback
    logger.warning(f"First query attempt failed validation: {errors}")
    messages.append({"role": "assistant", "content": raw_response})
    messages.append({
        "role": "user",
        "content": QUERY_GENERATION_RETRY.format(error="\n".join(errors)),
    })

    raw_response = await chat(messages)
    query_string = _extract_query(raw_response)
    errors = _validate_query(query_string)

    return query_string, errors
