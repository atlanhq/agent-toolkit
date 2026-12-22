import asyncio
import os

import pytest

os.environ.setdefault("ATLAN_API_KEY", "test-key")
os.environ.setdefault("ATLAN_BASE_URL", "http://localhost:9")

from fastmcp import Client  # noqa: E402

from server import mcp  # noqa: E402

INVALID_JSON_CALLS = {
    "create_glossaries": ("glossaries", "Invalid JSON format for glossaries parameter"),
    "create_glossary_terms": ("terms", "Invalid JSON format for terms parameter"),
    "create_glossary_categories": (
        "categories",
        "Invalid JSON format for categories parameter",
    ),
    "create_domains": ("domains", "Invalid JSON format for domains parameter"),
    "create_data_products": ("products", "Invalid JSON format for products parameter"),
}


async def _call(tool, arguments):
    async with Client(mcp) as client:
        return await client.call_tool(tool, arguments, raise_on_error=False)


@pytest.mark.parametrize("tool", sorted(INVALID_JSON_CALLS))
def test_invalid_json_is_reported_as_a_tool_error(tool):
    param, message = INVALID_JSON_CALLS[tool]

    result = asyncio.run(_call(tool, {param: "not json"}))

    assert result.is_error
    assert result.structured_content is None
    # The client gets the tool's own message, not an output-schema validation error.
    assert result.content[0].text.startswith(message)
