from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from infracircle_client import get, provider_path, query


class GetProviderTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        params = dict(tool_parameters)
        name = params.pop("name", None) or ""
        if not name.strip():
            raise ValueError("Give the provider's name, as find_servers gives it.")
        yield self.create_json_message(get(provider_path(name), query(params)))
