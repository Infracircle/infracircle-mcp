"""HTTPS client for infracircle's open API (https://infracircle.dev/docs/api)."""

from typing import Any
from urllib.parse import quote

import httpx

BASE_URL = "https://infracircle.dev/api/v1"
USER_AGENT = "infracircle-dify-plugin/0.0.2 (+https://github.com/Infracircle/infracircle-mcp)"
TIMEOUT = httpx.Timeout(20.0, connect=5.0)

# Parameters the API reads as whole numbers; Dify's number fields send floats.
INTEGERS = {"min_cores", "max_cores", "min_company_size", "min_reviews", "limit", "offset"}


def query(tool_parameters: dict[str, Any]) -> dict[str, str]:
    """The tool's parameters as the API's query string: empty ones left out, lists kept comma-separated."""
    params = {}
    for name, value in tool_parameters.items():
        if value is None or (isinstance(value, str) and not value.strip()):
            continue
        if isinstance(value, bool):
            params[name] = "true" if value else "false"
        elif isinstance(value, (int, float)):
            params[name] = str(int(value)) if name in INTEGERS else str(value)
        else:
            params[name] = ",".join(part.strip() for part in str(value).split(",") if part.strip())
    return params


# A server request's fields the API reads as whole numbers; Dify's select fields send strings.
REQUEST_INTEGERS = {"cores", "ram_gb", "storage_gb", "port_gbps", "ipv4"}


def request_body(tool_parameters: dict[str, Any]) -> dict[str, Any]:
    """The tool's parameters as a server request's JSON body: empty ones left out for the API's defaults."""
    body = {}
    for name, value in tool_parameters.items():
        if value is None or (isinstance(value, str) and not value.strip()):
            continue
        body[name] = int(float(value)) if name in REQUEST_INTEGERS else (value.strip() if isinstance(value, str) else value)
    return body


def get(path: str, params: dict[str, str]) -> dict[str, Any]:
    """One GET to the API; an answer other than 200 is raised with the API's own message."""
    with httpx.Client(base_url=BASE_URL, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT}) as client:
        response = client.get(path, params=params)
    return answer(response)


def post(path: str, body: dict[str, Any]) -> dict[str, Any]:
    """One JSON POST to the API; an answer other than 200 is raised with the API's own message."""
    with httpx.Client(base_url=BASE_URL, timeout=TIMEOUT, headers={"User-Agent": USER_AGENT}) as client:
        response = client.post(path, json=body)
    return answer(response)


def answer(response: httpx.Response) -> dict[str, Any]:
    if response.status_code != 200:
        try:
            detail = response.json().get("detail") or response.json().get("error")
        except ValueError:
            detail = None
        raise ValueError(f"infracircle answered {response.status_code}: {detail or response.text[:300]}")
    return response.json()


def provider_path(name: str) -> str:
    return "/providers/" + quote(name.strip(), safe="")
