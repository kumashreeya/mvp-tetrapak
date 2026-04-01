import json
import uuid
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Any
from strawberry.fastapi import GraphQLRouter

from config import settings
from data.data_service import MockDataService
from schema.schema import schema, get_schema_sdl
from llm.graphql_generator import generate_graphql_query
from llm.result_interpreter import interpret_result

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize the data service (swap this for a real implementation later)
data_service = MockDataService()


async def get_context():
    return {"data_service": data_service}


# FastAPI app
app = FastAPI(
    title="Industrial Data Assistant",
    description="Natural Language to GraphQL Industrial Data Assistant",
    version="1.0.0",
)

# CORS
origins = [o.strip() for o in settings.cors_origins.split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount GraphQL endpoint
graphql_app = GraphQLRouter(schema, context_getter=get_context)
app.include_router(graphql_app, prefix="/graphql")


# --- Chat API ---

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class TableData(BaseModel):
    columns: list[str]
    rows: list[list[Any]]


class AssistantMessage(BaseModel):
    graphql_query: Optional[str] = None
    raw_result: Optional[dict] = None
    table_data: Optional[TableData] = None
    explanation: Optional[str] = None
    error: Optional[str] = None


class ChatResponse(BaseModel):
    conversation_id: str
    user_message: str
    assistant_message: AssistantMessage


def _extract_table_data(result: dict) -> Optional[TableData]:
    """Extract tabular data from GraphQL result by finding the first list of dicts."""
    for key, value in result.items():
        if isinstance(value, list) and len(value) > 0 and isinstance(value[0], dict):
            columns = list(value[0].keys())
            rows = []
            for item in value:
                rows.append([item.get(col) for col in columns])
            return TableData(columns=columns, rows=rows)
    return None


@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    conversation_id = request.conversation_id or str(uuid.uuid4())

    try:
        # Step 1: Introspect schema SDL at runtime
        schema_sdl = get_schema_sdl()
        logger.info(f"Processing question: {request.message}")

        # Step 2: Generate GraphQL query via LLM
        graphql_query, errors = await generate_graphql_query(request.message, schema_sdl)

        if errors:
            return ChatResponse(
                conversation_id=conversation_id,
                user_message=request.message,
                assistant_message=AssistantMessage(
                    graphql_query=graphql_query,
                    error=f"Could not generate a valid GraphQL query. Validation errors: {'; '.join(errors)}. Please try rephrasing your question.",
                ),
            )

        # Step 3: Execute GraphQL query in-process
        result = await schema.execute(
            graphql_query,
            context_value={"data_service": data_service},
        )

        if result.errors:
            error_messages = [str(e) for e in result.errors]
            return ChatResponse(
                conversation_id=conversation_id,
                user_message=request.message,
                assistant_message=AssistantMessage(
                    graphql_query=graphql_query,
                    error=f"GraphQL execution error: {'; '.join(error_messages)}",
                ),
            )

        raw_result = result.data or {}

        # Step 4: Extract table data
        table_data = _extract_table_data(raw_result)

        # Step 5: Interpret results via LLM
        explanation = await interpret_result(request.message, graphql_query, raw_result)

        return ChatResponse(
            conversation_id=conversation_id,
            user_message=request.message,
            assistant_message=AssistantMessage(
                graphql_query=graphql_query,
                raw_result=raw_result,
                table_data=table_data,
                explanation=explanation,
            ),
        )

    except Exception as e:
        logger.exception("Error processing chat request")
        return ChatResponse(
            conversation_id=conversation_id,
            user_message=request.message,
            assistant_message=AssistantMessage(
                error=f"An unexpected error occurred: {str(e)}",
            ),
        )


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.backend_port)
