# infracircle MCP server

Find bare metal servers from your AI assistant. [infracircle](https://infracircle.dev) lists the dedicated servers of thousands
of providers with their monthly price, CPU, cores, RAM, storage, transfer, location, and each provider's rating and reliability. This
server lets Claude, Gemini, Cursor, VS Code or any MCP client search them.

**URL:** `https://infracircle.dev/mcp` (Streamable HTTP). No key, no account. Docs: https://infracircle.dev/docs/mcp

## Add it

- **Claude Code plugin** (the server and the skill): `/plugin install infracircle --marketplace Infracircle/infracircle-mcp`
- **Claude Code, the server alone:** `claude mcp add --transport http infracircle https://infracircle.dev/mcp`
- **Gemini CLI extension** (the server and the skill): `gemini extensions install https://github.com/Infracircle/infracircle-mcp`
- **Codex plugin** (the server and the skill): `codex plugin marketplace add Infracircle/infracircle-mcp`, then `codex plugin add infracircle@infracircle`
- **Antigravity plugin** (the server and the skill): `agy plugin install https://github.com/Infracircle/infracircle-mcp`
- **Kiro power** (the server and the skill): Powers > Add Custom Power > Import power from GitHub, `https://github.com/Infracircle/infracircle-mcp`
- **Replit Agent:** [Add to Replit](https://replit.com/integrations?mcp=eyJkaXNwbGF5TmFtZSI6ImluZnJhY2lyY2xlIiwiYmFzZVVybCI6Imh0dHBzOi8vaW5mcmFjaXJjbGUuZGV2L21jcCJ9), or Integrations > Add custom > Add personal MCP server, URL `https://infracircle.dev/mcp`; the skill: `npx skills add Infracircle/infracircle-mcp -a replit`
- **Mistral Vibe plugin** (the server and the skill): `git clone https://github.com/Infracircle/infracircle-mcp ~/.vibe/plugins/infracircle`
- **Le Chat** (Mistral): Connectors > Add Connector > Custom MCP Connector, URL `https://infracircle.dev/mcp`, no authentication
- **Claude.ai and Claude Desktop:** Settings > Connectors > Add custom connector, URL `https://infracircle.dev/mcp`
- **Cursor** (`~/.cursor/mcp.json`): `{"mcpServers": {"infracircle": {"url": "https://infracircle.dev/mcp"}}}`
- **VS Code** (`.vscode/mcp.json`): `{"servers": {"infracircle": {"type": "http", "url": "https://infracircle.dev/mcp"}}}`
- **Microsoft 365 Copilot, Copilot Studio and Foundry:** the app package in [`microsoft/`](microsoft) (`infracircle-microsoft365.zip`: its manifest, tools and icons), no authentication

Privacy policy: https://infracircle.dev/docs/privacy. Terms: https://infracircle.dev/docs/terms. Support: https://infracircle.dev/docs#talk-to-us

Then ask: *"I need a bare metal server in Europe with 16 cores and 128 GB of RAM under $200 a month. Which ones fit?"*

## Tools

- **`find_servers`**: servers for a need: `min_cores`, `min_ram_gb`, `min_storage_gb`, `max_price_usd` (a month), `countries`,
  `regions`, `disk_types`, `ecc`, `arch`, `cpu`, and more. Every argument is optional, and it adds no filter of its own beyond servers
  in stock. The most CPU comes first (PassMark's CPU Mark); `sort: "price"` gives the cheapest first.
- **`get_provider`**: one provider's rating, reviews, the uptime its SLA promises, its outages in the last 90 days and its servers.
- **`make_server_request`**: when the user asks to post one: their own email, their name if they give it, and the server they need
  (cores, RAM, storage, disk type, speed, transfer, location, budget and the rest, each with a default) with anything else in
  `note`. We email the user one link, and nothing is posted until they open it and press Post my request: the request then goes up in the
  Server requests of [our forum](https://infracircle.dev/community), where providers answer it with their own offers. It is
  public, under their name. The email is never shown. No key, no account.

Each server comes with its price a month in US dollars and in its own currency, its specs and its order page at its provider.

## The API

The same searches without MCP: `GET https://infracircle.dev/api/v1/servers?min_cores=16&min_ram_gb=128&regions=Europe&max_price_usd=200`
and `GET https://infracircle.dev/api/v1/providers/<name>`. OpenAPI spec: https://infracircle.dev/api/v1/openapi.json. Docs: https://infracircle.dev/docs/api

## The skill

`skills/infracircle/SKILL.md` lets Claude or any agent that reads skills search the same servers through the API or the MCP server.
