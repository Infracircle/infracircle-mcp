# n8n-nodes-infracircle

infracircle's open API finds bare metal servers by cores, RAM, storage, price and place, with each provider's rating and outages, and posts server requests that providers answer with their own offers. No key, no account.

This n8n community node calls it from your workflows, and from an AI Agent as a tool.

## Install

In n8n: **Settings > Community nodes > Install**, then `n8n-nodes-infracircle`. See n8n's [community nodes installation guide](https://docs.n8n.io/integrations/community-nodes/installation/).

## Credentials

None. The API is open: there is no key and no account. Your n8n needs to reach `https://infracircle.dev` on port 443.

## Operations

- **Server > Get Many**: find bare metal servers for a need. Every filter is optional: cores, RAM, storage, a budget a month, countries or regions, disk types, ECC memory, CPU, port speed, transfer, provider rating, stock. The most CPU comes first, or the cheapest with **Sort**. Up to 50 servers a call; **Skip** pages on.
- **Provider > Get**: one provider: its rating out of 5 stars and how many reviews it stands on, the uptime its SLA promises, its outages in the last 90 days, where its servers are, and its servers in stock.
- **Server Request > Create**: posts the user's server request on the [infracircle forum](https://infracircle.dev/community), where bare metal providers answer it with their own offers, often a better deal than the listed prices. Give the user's own email, their name if they give it, and under **Server Needed** the server they need (cores, RAM, storage, disk type, speed, transfer, location, budget and the rest, each with a default) and anything else in **Note**. It emails the user one link and answers at once: nothing is posted until they open the link and press Post my request, and the request then goes up public under their name. As an AI Agent's tool, use it only when the user asks to post one, and tell them both: check your email to post it, and it goes up public.

Each server comes with its provider, CPU, cores, RAM, storage, transfer, port speed, locations, monthly price in US dollars, stock, and its order page.

## Example

Find the 10 cheapest servers in Europe with at least 16 cores, 128 GB of ECC RAM and NVMe disks under $200 a month: **Server > Get Many**, Limit 10, Filters: Regions Europe, Fewest Cores 16, Least RAM (GB) 128, ECC Memory Only, Disk Types NVMe Only, Budget a Month (USD) 200, Sort Price.

## Links

- Source: https://github.com/Infracircle/infracircle-mcp/tree/main/n8n
- API docs: https://infracircle.dev/docs/api
- Support: wayne@infracircle.dev

## License

MIT
