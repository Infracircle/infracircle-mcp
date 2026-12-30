from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from infracircle_client import post, request_body


class MakeServerRequestTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        body = request_body(tool_parameters)
        if "@" not in body.get("email", ""):
            raise ValueError("Give the user's own email address: the link that posts the request goes there.")
        yield self.create_json_message(post("/server-requests", body))
