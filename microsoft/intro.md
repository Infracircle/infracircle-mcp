# infracircle

Find bare metal servers for what you need and for your money. [infracircle](https://infracircle.dev) lists the dedicated
servers that hosting providers sell, one row each, and this connector lets Microsoft 365 Copilot, Copilot Studio and Foundry agents
search them.

**MCP server:** `https://infracircle.dev/mcp` (Streamable HTTP). No key, no account, no sign-in.

## Tools

Both tools only read infracircle's own list of servers. Neither writes anything.

- **find_servers**: servers for a need, by cores, RAM, storage, a budget a month, country or region, disk type and CPU. Each comes
  with its price a month in US dollars, its specs, where it is and its order page at its provider. The most CPU comes first; under a
  budget, the most CPU that budget buys.
- **get_provider**: one hosting provider's rating out of 5 stars, its reviews, the uptime its SLA promises, its outages in the last
  90 days, its countries and its servers in stock.

## Sample prompts

| Prompt | What it does |
|---|---|
| Find a dedicated server in Europe with 16 cores for under $200 a month. | Calls find_servers with min_cores 16, regions Europe and max_price_usd 200, and gives the first three servers with their provider, CPU, RAM, storage, price and order page. |
| What's the cheapest bare metal server with 128 GB of RAM? | Calls find_servers with min_ram_gb 128 and sort price, and names the cheapest servers first. |
| Is Hetzner a reliable dedicated server provider? | Calls get_provider for Hetzner and gives its rating, reviews, promised uptime and recent outages. |

## Known issues and limitations

- Prices are what each provider's site shows when infracircle last read it; the order page has the price that holds.
- infracircle sells no servers: you order each one on its provider's own site.

## Support

wayne@infracircle.dev. Privacy: https://infracircle.dev/docs/privacy. Terms: https://infracircle.dev/docs/terms. Docs:
https://infracircle.dev/docs/mcp
