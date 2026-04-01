import json

from .ollama_client import chat
from .prompt_templates import (
    RESULT_INTERPRETATION_SYSTEM,
    RESULT_INTERPRETATION_USER,
)


async def interpret_result(question: str, graphql_query: str, result_data: dict) -> str:
    """Use the LLM to explain GraphQL query results in plain English."""
    messages = [
        {"role": "system", "content": RESULT_INTERPRETATION_SYSTEM},
        {
            "role": "user",
            "content": RESULT_INTERPRETATION_USER.format(
                question=question,
                graphql_query=graphql_query,
                result_data=json.dumps(result_data, indent=2),
            ),
        },
    ]

    return await chat(messages)
