# Aragon Control MCP: Letting an AI Assistant Control Your Home

This guide walks you through connecting an AI assistant — Mistral Vibe,
Claude, ChatGPT, or another compatible app — to your Aragon Control MCP
server, so you can
control your home by typing or speaking to your assistant ("Turn on the
living room lights," "Close the office shutters").

## What you need before you start

- **Aragon Control MCP installed and running** on your Aragon Maestro
  device. If you haven't set that up yet, see the installer instructions
  that came with your software.
- **Your server's address (URL) and your owner password.** You'll find
  both of these in the Aragon Control MCP section of your Aragon Maestro
  app — it shows your server's address and lets you set the password
  you'll use to sign in when an assistant asks to connect. This is not
  your Mistral/Claude/ChatGPT/etc. account password.

## The one rule that matters everywhere

Wherever a client asks for a **Server URL**, always add `/mcp` to the end
of your address:

```
https://your-device-name.your-tailnet.ts.net/aragon-control/mcp
```

Leaving off `/mcp` is the single most common setup mistake — the
assistant will report a connection or "not found" error that looks like
something is broken, when really the address is just missing its last
piece. Double-check this first if a connection ever fails.

---

## Mistral Vibe (formerly Le Chat)

Mistral Vibe is the assistant from Mistral AI, a French company based in
Paris. It was called Le Chat until May 2026 and is still at the same
address, [chat.mistral.ai](https://chat.mistral.ai).

**Tested:** confirmed working with an Aragon Maestro on the Mistral **Free** plan (December 2026).

**Why Mistral first:**

- **A European company under EU law.** Mistral AI is based in the EU, so
  it is directly subject to EU legislation, including the GDPR (the EU
  data protection law).
- **Data hosted in the EU.** According to Mistral, your data is hosted in
  the European Union by default. Where Mistral uses service providers
  outside the EU, it states that these contracts carry the safeguards the
  GDPR requires.
- **No paid plan needed.** Custom connectors can be added on the Free,
  Pro and Student plans.
- **Only a web browser.** No Mistral desktop app is required.

### Step 1: Sign in to Mistral Vibe

1. In your browser, go to [chat.mistral.ai](https://chat.mistral.ai).
2. Sign in, or click **Sign up** and create a free account.

### Step 2: Open the Connectors page

In the **left sidebar**, open **Connectors**. Depending on your account,
it may instead be under **Context → Connectors** or under your **account
avatar → Settings → Connectors**.

On the Free, Pro and Student plans you are the administrator of your
account and can add connectors yourself. On a **Team** or **Enterprise**
plan, an administrator must add the connector (see "For administrators"
below).

### Step 3: Add the connector

1. Click **+ Add Connector** and switch to the **Custom MCP Connector**
   tab (not the list of ready-made connectors).
2. **Connector name:** enter a name **without spaces or special
   characters**, for example `AragonControl`.
3. **Server URL:** enter your address with `/mcp` on the end, as above.
4. **Description** is optional.
5. Click **Connect** (some accounts show **Add connector**).

### Step 4: Sign in with your owner password

Vibe detects the sign-in method by itself. You are taken to an **Aragon
Maestro** sign-in page: enter your **owner password** there (not your
Mistral password). After signing in, you are sent back to Vibe,
connected.

### Step 5: Check that it works

Start a **new chat** and ask: *"List the tools available from the
AragonControl connector."* You should see the Aragon tools. From then
on, just ask in plain language, for example *"Turn on the living room
lights."* Vibe chooses the connector by itself.

**Approving actions (optional):** open **Connectors → My Connectors**,
click your Aragon card and open the **Functions** tab. There you can turn
on **Always allow** for single tools, so that Vibe does not ask each
time. Turn it on only for the actions you are comfortable with.

### If Mistral Vibe does not connect

| Problem | What to do |
|---|---|
| "Connection failed" or nothing happens | Enter the server URL again: it must start with `https://`, end in `/mcp` and have no spaces before or after it |
| The name is refused | Remove spaces and special characters from the connector name |
| No Connectors option | You are on a Team or Enterprise plan: ask your administrator to add the connector |
| The tools do not appear in the chat | Start a **new** chat; the connector's tools are loaded when a chat starts |
| The sign-in page fails | Close it and click **Connect** again |
| Disconnect later | **Connectors → My Connectors** → disconnect |

### For administrators (Team and Enterprise plans only)

1. Go to [console.mistral.ai](https://console.mistral.ai) (Mistral Studio)
   and sign in as an administrator.
2. Open **Connectors** and click **+ Add Connector**.
3. Choose **Custom MCP Connector**, enter the name and the server URL
   with `/mcp`, and save.
4. The connector is then available to the members of your workspace.
   Each member signs in with the Aragon owner password the first time.

## Claude (claude.ai and Claude Desktop)

1. Open **Settings → Connectors → Add custom connector.**
2. **Server URL:** enter your address with `/mcp` on the end, as above.
3. **Authentication:** leave it as detected ("Always required" / "Sign in
   now") — no need to change this.
4. **OAuth client:** choose **"No client ID — register one
   automatically"** (this may also be labeled "Register automatically").
   Do **not** choose "Use Anthropic's hosted client metadata," even
   though it may be marked "Recommended" — that option doesn't work with
   this server.
5. Leave **Additional request headers** empty.
6. Submit. You'll be redirected to an **Aragon Maestro** sign-in page —
   enter your **owner password** there (this is not a Claude account
   login). After signing in, you'll be sent back to Claude and connected.

Once connected, you can talk to your assistant in plain language — in
English or, if your assistant supports it, in another language you
speak, since the assistant translates your request before it reaches
your Maestro system. Ask it to list your rooms, check a light's status,
or turn things on and off.

**If a previously-working connection starts showing "Connection issue" or
"Couldn't connect":** don't just click Reconnect — try removing the
connector and adding it again from scratch if a couple of reconnect
attempts don't fix it.

**Note:** the sign-in page you're redirected to is branded "Aragon
Maestro," while the connector itself is named "Aragon Control MCP" in
your connectors list. That's expected — the sign-in page is about the
home system you're granting access to, not the connector's name.

**If you previously set this connector up in Claude Desktop using a
manually-edited configuration file** (an older, unofficial method): remove
that old entry and fully restart Claude Desktop before adding the
official connector as described above. Running both at once can cause
problems.

## ChatGPT

**Enable Developer mode first:** in [ChatGPT](https://chatgpt.com/), open
**Settings → Security and login** and turn on **Developer mode** —
custom connectors only appear once this is on. Then use the same server
URL (with `/mcp`) and choose automatic/dynamic OAuth registration, same
as above.

**Plan requirement:** tested and confirmed working on a personal ChatGPT
**Free** plan, including full control (not just reading status) — you
should not need a paid plan for this.

**If creating the connector fails on the first attempt** with an error
like "doesn't support Dynamic Client Registration": delete the connector
and add it again. This has been observed to fail once and then succeed
immediately on a second attempt with no other change — it appears to be
ChatGPT itself not completing its discovery process the first time,
rather than anything wrong with your server or address.

**The first time you use it, right after installing and connecting:**
use the **"Try in chat"** button on the Aragon plugin's page under
**Installed Plugins**.

**If a command in your own language doesn't work at first** ("Jag kunde
inte tända lamporna just nu — anslutningen till hemstyrningen
misslyckades" / "couldn't turn on the lights — the connection to the home
system failed"), try the same request once in English, then try your own
language again.

## Perplexity

Perplexity supports custom remote connectors using the same kind of
connection as above (OAuth with automatic client registration).

**Plan requirement:** setting up a *custom* MCP connector in Perplexity
requires a **paid Perplexity account** — it isn't available on the free
tier.

## Grok

According to xAI's own documentation, Grok's **Free** plan includes
Connectors, and custom MCP connectors can be added by entering a server
URL — so this may not require a paid SuperGrok plan, despite earlier
assumptions. **This has not yet been tested end-to-end against Aragon
Control MCP**, so treat it as unconfirmed rather than a guarantee. If you
try it, the same steps should apply: enter your server URL with `/mcp` on
the end and choose automatic/dynamic OAuth client registration.

## Other assistants

If your assistant supports connecting to custom remote MCP servers with
OAuth 2.0/2.1 and automatic (dynamic) client registration, the same
steps should apply: enter your server URL with `/mcp` on the end, choose
automatic OAuth client registration, and sign in with your Aragon Maestro
owner password when prompted. If you run into trouble with an assistant
not listed here, please get in touch and let us know what happened.
