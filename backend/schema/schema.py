import strawberry

from .query import Query

schema = strawberry.Schema(query=Query)


def get_schema_sdl() -> str:
    """Return the full GraphQL schema as SDL string via introspection."""
    return str(schema)
