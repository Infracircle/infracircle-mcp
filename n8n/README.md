# n8n-nodes-infracircle

infracircle's open API finds bare metal servers by cores, RAM, storage, price and place, with each provider's rating and outages. No key, no account.

This n8n community node calls it from your workflows, and from an AI Agent as a tool.

## Install

In n8n: **Settings > Community nodes > Install**, then `n8n-nodes-infracircle`. See n8n's [community nodes installation guide](https://docs.n8n.io/integrations/community-nodes/installation/).

## Credentials

None. The API is open: there is no key and no account. Your n8n needs to reach `https://infracircle.dev` on port 443.

## Operations

- **Server > Get Many**: find bare metal servers for a need. Every filter is optional: cores, RAM, storage, a budget a month, countries or regions, disk types, ECC memory, CPU, port speed, transfer, provider rating, stock. The most CPU comes first, or the cheapest with **Sort**. Up to 50 servers a call; **Skip** pages on.
- **Provider > Get**: one provider: its rating out of 5 stars and how many reviews it stands on, the uptime its SLA promises, its outages in the last 90 days, where its servers are, and its servers in stock.

Each server comes with its provider, CPU, cores, RAM, storage, transfer, port speed, locations, monthly price in US dollars, stock, and its order page.

## Example

Find the 10 cheapest servers in Europe with at least 16 cores, 128 GB of ECC RAM and NVMe disks under $200 a month: **Server > Get Many**, Limit 10, Filters: Regions Europe, Fewest Cores 16, Least RAM (GB) 128, ECC Memory Only, Disk Types NVMe Only, Budget a Month (USD) 200, Sort Price.

## Links

- Source: https://github.com/Infracircle/infracircle-mcp/tree/main/n8n
- API docs: https://infracircle.dev/docs/api
- Support: wayne@infracircle.dev

## License

MIT
