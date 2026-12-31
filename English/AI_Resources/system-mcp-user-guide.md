# Aragon System MCP: Letting an AI Assistant Check Your Maestro

The Aragon System MCP lets an AI assistant, the Aragon chat on your Maestro or one such as Claude,
look inside your
Aragon Maestro and find out why something does not work: a satellite that
does not react, voice commands that do nothing, a slow system after an
update. You describe the problem in your own words; the assistant checks the
Maestro itself and explains what it finds.

It only reads. It never changes a setting, restarts anything or switches a
device.

There are two ways to use it:

1. **The Aragon chat on your Maestro** (recommended). The Maestro's own chat
   page, powered by AI Boost, has the System MCP built in. It is always on
   and enabled, and it needs no additional account.
2. **Your own AI assistant**, such as Mistral Vibe, Claude or ChatGPT,
   through a connector. This needs Remote Connect and an account with that assistant.
   It is off until you switch it on, and it switches itself off after 48
   hours.

## What it can check

| Area | What the assistant can see |
| ----------- | ------------------------------------------------------------ |
| Health | The Maestro's full health check: packages, services, ports, voice models, the gateway, the AI assistant, AI Boost, the alarm service, disk and memory; the location set on the Maestro page |
| Errors | Warnings and errors in the logs of each Aragon service, with each time they happened |
| Changes | Language switches, voice training, AI Boost settings saved, reboots (and what started them), sign-ins, the last update and what it changed |
| Performance | CPU, memory, swap and temperature over the last hours, and which program caused a peak |
| Speech | How many voice commands went to AI Boost, how fast the answers came, retries (counts only) |
| KNX gateway | Gateway type and address, whether the connection works, the devices and rooms Aragon loaded from it; the KNX interface next to another gateway |
| Satellites | Each satellite's room, wake word, firmware and network connection; satellites the Maestro cannot find |
| Setup | The setup steps of the user guide, each with this Maestro's status, and the next step to do |
| Guides | Aragon's own guides and videos, so the answer can point you to the right page |

## What is shared, and what never is

The assistant sees system information: states, versions, settings without
their secret values, and log lines. In the Aragon chat this information goes
to the AI Boost service (Scaleway in Paris, EU); through Mistral Vibe, to Mistral AI (a company
based in the EU, which hosts data in the EU by default); through Claude, to
Anthropic; through another assistant, to that assistant's company.

This includes the location set on the Maestro page, city and country only (since
aragon-ai 2.3.26). It is also in the support report.

Never shared:

- **Passwords and keys.** They are removed from everything the connector
  returns, including the user name and password of your KNX gateway.
- **What was said at home.** Speech is reported as counts and times only,
  never as text.
- **Recordings.** The connector has no access to audio.

## Option 1: The Aragon chat on your Maestro (recommended)

The quickest way. The System MCP is always on and enabled in the Maestro's
own chat page, powered by AI Boost. No additional account is needed: no
Mistral, Claude or ChatGPT account, no Remote Connect and no Remote support switch.

**What you need:** AI Boost set up and turned on on your Maestro. If you have
not set it up yet, see [Setting Up AI Boost](cloud-ai-server-setup-guide.md).

1. Open the chat with **Aragon AI Chat** at the top of the Maestro page. **Aragon
   System** is already on in every new chat.
2. Describe the problem as you would to a person. For example:

   - "My Maestro no longer reacts to voice commands. Find out why and tell me
     what you checked."
   - "The satellite in the living room doesn't react. What is wrong?"
   - "Voice commands don't switch any lights. Is my KNX gateway connected?"
   - "Since the last update something is broken. What changed?"
   - "Was anything unusual on my Maestro yesterday between 18:00 and 22:00?"
   - "How do I change the wake word of a satellite?"
   - "Help me set up the Aragon system: what are the steps, and what is still to
     do?"

The assistant chooses which checks to run. Good answers say what was
checked, what is normal and what is not, and link to the right Aragon guide.

Because the descriptions of the checks go with every message, each message to
AI Boost costs a little more. While the checks are offered, the chat
cannot open web pages. To use a chat without them, open **MCP Servers**, turn
**Aragon System** off and start a **New chat**. Opening the chat from the
Maestro page turns it on again.

## Option 2: Mistral Vibe, Claude, ChatGPT or another AI assistant

Your own AI assistant can run the same checks through a connector. This
access is off until you switch it on, and it switches itself off after 48
hours.

### What you need before you start

- **Remote Connect set up** on your Maestro, with an owner password. This is
  the same password you use for Aragon Control MCP. If you have not set it
  up yet, see [Aragon Control MCP: Letting an AI Assistant Control Your
  Home](mcp-client-setup-guide.md).
- **An AI assistant that supports custom connectors**, for example Mistral
  Vibe (any plan, including Free), Claude (claude.ai or Claude Desktop) or
  ChatGPT with Developer mode on.

### Step 1: Switch it on

1. Open the Maestro page and choose **Remote access** in the menu. The card is
   **REMOTE SUPPORT**.
2. Click **Turn on for 48 hours** and enter your owner password.
3. The card shows until when it is on, and your connector address with a
   copy button.

You can click **Turn off now** at any time. The assistant then loses access
at once. Turning it on again starts a new 48-hour window and signs out any
assistant that was connected before: it has to sign in again. Changing the
owner password in the Aragon Control MCP section does the same.

### Step 2: Connect your assistant

Your connector address ends in `/aragon-system/mcp`:

```
https://your-device-name.your-tailnet.ts.net/aragon-system/mcp
```

Copy it from the Remote support card. Leaving off `/mcp` is the most common
setup mistake.

**Mistral Vibe (formerly Le Chat)**

**Tested:** confirmed working with an Aragon Maestro on the Mistral
**Free** plan (December 2026).

Mistral AI is a European company based in Paris. It is directly subject to
EU law, including the GDPR, and hosts your data in the EU by default. Only a
web browser is needed, and the Free plan is enough.

1. Go to [chat.mistral.ai](https://chat.mistral.ai), sign in and open
   **Connectors** in the left sidebar (on some accounts: **Context →
   Connectors**, or **account avatar → Settings → Connectors**).
2. Click **+ Add Connector** and switch to the **Custom MCP Connector** tab.
3. **Connector name:** a name without spaces or special characters, for
   example `AragonSystem`.
4. **Server URL:** your address, ending in `/mcp`. Click **Connect**.
5. On the **Aragon Maestro** sign-in page, enter your **owner password**
   (not your Mistral password). You are sent back to Vibe, connected.

On a Team or Enterprise plan, an administrator adds the connector in
[console.mistral.ai](https://console.mistral.ai). For more detail, see the
Mistral Vibe section of [Aragon Control MCP: Letting an AI Assistant
Control Your Home](mcp-client-setup-guide.md).

**Claude (claude.ai and Claude Desktop)**

1. Open **Settings → Connectors → Add custom connector** and give it a name,
   for example "Aragon System".
2. **Server URL:** your address, ending in `/mcp`.
3. **OAuth client:** choose **"No client ID — register one automatically"**.
   Do not choose "Use Anthropic's hosted client metadata".
4. Leave **Additional request headers** empty and submit.
5. On the **Aragon Maestro** sign-in page, enter your **owner password**
   (not your Claude password). You are sent back to Claude, connected.

**ChatGPT:** turn on **Developer mode** in **Settings → Security and login**,
then add a connector with the same address and automatic OAuth registration.

Aragon Control MCP and the System MCP are two separate connectors with two
addresses. You can have both: one controls your home, the other checks it.

### Step 3: Ask your question

Start a new chat, make sure the connector is turned on in that chat, and
ask your question as in Option 1.

**Seeing each check before it runs:** because the checks only read, your
assistant may run them without asking. In Mistral Vibe, open **Connectors →
My Connectors**, click the connector and, in the **Functions** tab, leave
**Always allow** off for the checks you want to approve. In Claude, open the
connector's settings and set the tools you want to see, for example **Recent
errors** and **Support report**, to **Needs approval**.

## Sending a report to Aragon support

Ask the assistant: *"Make a support report and give it to me as text to send
to Aragon support."* The report holds the same facts the assistant saw, with
the date and time, so support sees exactly what was checked. Make a second
report after a fix to show what changed.

## If your assistant does not connect

- **"Couldn't connect" or "service unavailable":** Remote support is off, or
  its 48 hours have ended. Turn it on again on the Maestro page and
  reconnect.
- **The connection worked before and now asks you to sign in again:** Support
  access was turned on again, which signs out earlier connections. Sign in
  with your owner password.
- **Reconnect does not help:** remove the connector in your assistant and
  add it again.
- **Mistral Vibe: the tools do not appear:** start a new chat; Vibe loads the
  connector's tools when a chat starts.
- **The card says "Remote Connect is not connected":** the Maestro is not
  connected to Tailscale right now. Remote support works again by itself as
  soon as Remote Connect is connected; there is no need to turn it off and on.
- **The address does not answer at all:** Remote Connect must be set up and
  reachable. Check the Remote Connection status on the Maestro page.

## Limits

- The assistant explains; it does not repair. You or Aragon support make the
  change.
- It cannot check a Maestro that is switched off or has no internet
  connection.
- It sees the KNX gateway, the satellites and the Node-RED flow from the
  Maestro's side: whether they answer and what they report, not their own
  internal settings.
