# Privacy policy

This plugin connects Dify to [infracircle](https://infracircle.dev), a search of bare metal servers. It is maintained by infracircle.

## What the plugin sends, and where

The plugin contacts one host, `https://infracircle.dev`, over HTTPS. Each search sends the tool's filters (such as cores, RAM, a budget, countries or a provider's name) and nothing else.

A server request (`make_server_request`) sends what the request is made of: the specs, the note, the email address and the name given to it. infracircle emails that address one link, and nothing else ever goes to it. Nothing is posted until the person opens the link and presses Post; the request then goes up public on the infracircle forum under their name. The email address is never shown.

It sends no key, no account, no conversation, no prompt, no file and nothing about the people using your Dify app. If your workflow or agent puts a user's own words into a field, those words are sent as that field.

No data goes to any third party. The plugin has no analytics, telemetry or tracking.

## What the plugin stores

Nothing. It writes no files, keeps no cache and keeps no log.

## What infracircle does with the requests

infracircle handles the requests under its own [privacy policy](https://infracircle.dev/docs/privacy). As it says there, its server logs each request (its time, address, IP address, app name, status and size) and keeps that log 7 days. It logs what each API call searched for, to see which searches work. Those logs leave out the email address and the name.

For a server request, its section [Your server requests](https://infracircle.dev/docs/privacy#your-server-requests) says what is kept and for how long:

- The email address, the name and the request are deleted after 24 hours if the link is never pressed.
- Once Post is pressed, the request is public on the forum under that name. The forum account made with the email address is kept until the person asks for it to be deleted.
- The link's record, with the email address, is deleted 30 days after it was sent.
- Kept longer: where the request came from, the email address's domain and a one-way hash of the address, never the address itself.

The requests come from your Dify server (or Dify Cloud), so the IP address infracircle sees is that server's, not your users'.

## The data returned

Search results are servers that providers publish on their own sites: prices, specs, locations and order links. They are not personal data about your users.

## Contact

wayne@infracircle.dev
