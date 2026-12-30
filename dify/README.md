# infracircle for Dify

Find bare metal servers inside Dify workflows, chatflows and agents, and post a server request that providers answer with their own offers.

[infracircle](https://infracircle.dev) lists the dedicated servers of thousands of providers: each server's monthly price, CPU, cores, RAM, storage, transfer and location, and each provider's rating and reliability.

## Setup

Install **infracircle** from the Marketplace, then add its tools to a workflow or an agent.

## Required APIs, credentials and connection

None. The plugin calls infracircle's open API (`https://infracircle.dev/api/v1`) over HTTPS, which is free and needs no key, account or sign-up. Your Dify server only needs a network connection to the host `infracircle.dev` on port 443.

## Tools

### Find bare metal servers (`find_servers`)

Finds servers that fit a need. Every filter is optional:

- cores, RAM, storage, and a budget a month in US dollars;
- countries or regions, disk types, ECC memory, CPU architecture or CPU name;
- port speed and monthly transfer;
- the provider's rating, reviews, company size and website language;
- new servers only, and in stock or not.

The most CPU comes first; set **Sort** to `price` for the cheapest first. Several countries, regions, disk types or providers are written comma-separated, as `DE, FI`.

Each server gives its price a month in US dollars and in its own currency, its specs, its provider's rating, the uptime promised, outages in the last 90 days, and its order page.

### Get a server provider (`get_provider`)

One provider by name, as `find_servers` gives it: its rating and reviews, the uptime its SLA promises, its outages in the last 90 days, where its servers are, and its servers in stock, the most CPU first.

### Make a server request (`make_server_request`)

Posts the user's server request on the [infracircle forum](https://infracircle.dev/community), where bare metal providers answer it with their own offers, often a better deal than the listed prices. It takes the user's own email (required), their name if they give it, the specs they need for one server (cores, RAM, storage, disk type, speed, transfer, location, budget and the rest, each with a default) and anything else in a note.

It emails the user one link and answers at once. Nothing is posted until they open the link and press Post my request; the request then goes up under their name, on a forum account made for them if they have none, and it is public. Tell the user both: check your email to post it, and it goes up public. One email an address every 5 minutes.

## Example

Ask an agent that has the tools: *"I need a bare metal server in Europe with 16 cores and 128 GB of RAM under $200 a month. Which ones fit?"*

## Links

- Source: https://github.com/Infracircle/infracircle-mcp (this plugin is in `dify/`)
- API docs: https://infracircle.dev/docs/api
- Privacy policy: https://infracircle.dev/docs/privacy
- Support: wayne@infracircle.dev
