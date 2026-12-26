from typing import Any

from dify_plugin import ToolProvider


class InfracircleProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        """The API is open: there is no key to check."""
