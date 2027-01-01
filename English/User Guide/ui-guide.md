# Aragon Maestro: User Interface Guide

This guide explains the Maestro's web page: what each page and card does and
where to find it. It is written for you and for AI assistants that answer
questions about Aragon. The names in **bold** are the words shown on the page
in English; the page also exists in German and French.

It describes the page of Aragon Maestro 2.15.1 and later, with the menu at the
left. If your page looks different, update Aragon first: menu **SYSTEM** →
**About & Updates**, then the update button in the first line.

## Opening the page

| Where you are | What to open |
| ------------- | ------------------------------ |
| At home | Type `find.heyaragon.com` in the browser and enter your network (for example `192.168.1.`). The search lists the Maestro; click it. You can also type the Maestro's IP address directly. |
| Away from home | With Remote Connection set up (page **Remote access**), open the Maestro's Tailscale address. |

## How the page is built

The menu at the left has twelve entries. Each one opens a page with one or more
cards. The Back button of the browser returns to the page before.

- **On a computer**, the menu button at the top left folds the menu to icons.
  The browser remembers it.
- **On a phone**, the menu is hidden. The menu button opens it.

The line at the top is the same on every page:

| At the top right | What it does |
| ------------- | ------------------------------ |
| **Aragon AI Chat** | Opens the Aragon AI Chat in a new window. |
| **EN**, **DE**, **FR** | The language of this page. The language you speak to Aragon in is separate, see [Recognition](#recognition). |
| **Log out** | Ends your session in this browser. |

While the Maestro is busy, for example when it learns new words, a line below
says so on every page. An arrow (↗) on a button means that it opens a new
window.

## The menu

| Group | Page | What you find there |
| ------------- | ------------- | ------------------------------ |
| | **Overview** | The state of the most important parts at a glance |
| **Home** | **Gateway and devices** | Connection to your smart home, new words, KNX interface, type of gateway |
| | **Satellites** | Satellites and sound events |
| | **Location and time** | City, time zone and time |
| **Voice** | **Recognition** | What Aragon hears, language of the voice commands, fine-tuning |
| | **Voices** | Voice of the Maestro, voice of the language spoken at home, online voice |
| **AI** | **AI Boost** | AI service on the internet, web search |
| | **AI assistants** | Aragon AI Chat, Talk to Home, Aragon Control MCP |
| **Automation** | **Automations** | Routines, Super Scenes, rules, presence |
| | **Alarms** | Alarms on the phones of your contacts, for example when somebody calls for help |
| **System** | **Remote access** | Remote Connection, remote support |
| | **System** | Updates, versions, network, Node-RED, log files, restart |
| | **Help** | Troubleshooting, voice commands, guides, installation, privacy |

## Overview

Each tile shows the state of one part and is a link to its settings. Green
means it works, yellow means that something needs your attention, grey means
that it is off or not known.

| Tile | Yellow means |
| ------------- | ------------------------------ |
| **Gateway** | There is no connection to the gateway. |
| **KNX interface** | The Maestro has no connection to the KNX interface. The tile is there only when the interface is switched on. |
| **Satellites** | No satellite was found, or one of them needs a check, for example because it has no room. |
| **Location** | No location is set, or it still has to be checked. |
| **Language of the voice commands** | It is not the language of this page. This is fine if you want it so. |
| **Alarms** | Alarms are switched on but cannot be sent, the KNX sensors have no connection, or nobody has confirmed an open alarm yet. |
| **Updates** | A new version is available. |

## Gateway and devices

- **Gateway Configuration**: the dialog for your smart home gateway, with its
  IP address (found gateways are listed), user name and password where needed,
  and the connection status. After a change, allow up to two minutes.
- **Train new words**: teaches Aragon the names of your rooms, devices and
  scenes. Run it after you add or rename a room or device in the gateway. It
  takes a minute or two. You can include SONOS favorites.
- **KNX interface**: a second connection, straight to KNX, next to your gateway, see
  [below](#knx-interface). The card is not there with an all-KNX gateway, which is
  connected to KNX itself.
- **Change the type**: switches to another type of gateway.
- **Forget settings**: clears the settings of all gateways (addresses,
  user names, passwords).

### KNX interface

With a gateway that is not all-KNX, for example a Jung SVS or a Gira X1, the Maestro
can also hear KNX directly. Then

- KNX sensors, such as water sensors, can raise [alarms](#alarms), and
- [routines](#automations) can react to a KNX group address. Routines that react to a
  device, or to any light of a room, need an all-KNX gateway.

Voice commands still go through your gateway.

Enter the IP address of a KNX IP interface and switch on **Use a KNX interface**. It may
be the same address as that of the gateway, if the gateway is also a KNX IP interface.
After a few seconds the status says **Connected**. If not:

| Status | What to do |
| ------------- | ------------------------------ |
| Cannot be reached | Check the IP address, and that the interface is switched on. KNX Secure is not supported. |
| No free connection | A KNX IP interface serves only a few devices or programs at the same time. Close one of them, for example the ETS, or use another interface. |
| The KNX service is not running | Restart the Maestro. If it stays, contact support. |

## Satellites

1. Connect the satellite (PoE cable, or USB power and Ethernet for the WL
   model). After about a minute it plays a sound.
2. Click **Refresh Satellites**. The list below shows the satellites found,
   each with its room and its IP address. A yellow line says what to check:
   no room is assigned, another satellite has the same room, the room is not
   in the list of rooms of the gateway, or the satellite does not answer.
3. Click **Settings** beside a satellite. The dialog **Satellite Settings**
   opens.
4. **Sound Events**: choose the room where sounds are detected (one room). It
   needs at least one satellite whose **Wakeword system** is set to Centralized.
   **Sound Event Charts** shows the sounds that were detected.

In **Satellite Settings**:

| Setting or button | What it does |
| ------------- | ------------------------------ |
| **Room** | The room the satellite is in. Each satellite needs a room of its own. |
| **Volume** | Loudness of the satellite. |
| **Wakeword** | The word that wakes the satellite. Choose one whose language matches the satellite's language. |
| **Wakeword system**, **Wakeword pronouciation**, **Sensitivity:** | How the wake word is detected. |
| **Single Device Response** | Only the first satellite that heard you answers. |
| **Play sound when activated** | A beep when the satellite wakes up: wait for it before speaking. |
| **No Visual Feedback** | No blue light. |
| **Use DeepFilterNet noise suppression** | Better understanding in noisy rooms. |
| **Wi-Fi** | Connects the satellite to Wi-Fi (2.4 GHz only). |
| **Open App**, **Restart App**, **Reboot**, **PowerOff** | Open the satellite's own page, restart its app, restart it, or switch it off (to start it again, unplug and plug in the cable). |
| **Upgrade** | Updates the satellite's software (several minutes, do not interrupt). |
| **Download Wakewords** | Loads the available wake words. |
| **Test Audio**, **Play a test sound** | Records 5 seconds and plays them back, or plays a test sound. |

## Location and time

**Location Settings**: the nearest larger city. It is used for the weather, for
sunrise and sunset, and for rules and routines. **Change** opens the
search for a city. Afterwards, run **Train new words** (page
[Gateway and devices](#gateway-and-devices)): then Aragon also understands the name of
the city in "What's the weather in ...?"

Some Maestros were delivered with Valbonne, France as their location. The page
then asks whether it is right: click **Yes, this is correct**, or change it.

**Time zone and time**: shows the time and the time zone. **Change** sets the time
zone, and whether the time is set automatically or by hand.

## Recognition

**The two languages.** The language of the page and the language of the voice
commands are separate. You can use the page in English and speak German. Only
what you write for Aragon, in Super Scenes and rules, has to be in the language
of the voice commands; the page says so there. With AI Boost, commands can be
spoken in other languages too.

| Button | What it does |
| ------------- | ------------------------------ |
| **See what's heard** | Opens a page that shows what Aragon heard and how it understood it. Useful when a command is not carried out. |
| **Train new words** | Teaches Aragon new names, see [Gateway and devices](#gateway-and-devices). |
| **Restart Voice App** | Restarts the voice application without restarting the Maestro. The first thing to try when voice control stops reacting. |
| **Change the language** | Changes the language you speak to Aragon in: English, German or French. The voice assistant for that language is installed; Aragon does not react for a few minutes. |
| **Set rapid or thoughtful** | Sets how long Aragon waits for you to finish speaking. Suggested: experienced 0-1, average 1-3, beginner 2-4. |
| **Fine-tune Recognition** | Sets how sure the on-board speech recognition has to be (0.95 by default; lower is faster, higher is more accurate). Not used while **Always use AI Boost** is on. |

## Voices

- **Voice of the Maestro**: the button **Voice** opens the dialog to choose
  the voice and to try it with a text of your own. Spoken answers can also go to
  the SONOS speaker in the same room.
- **Voice of the language spoken at home**: for homes that speak another
  language than the Maestro's. It needs AI Boost, where you choose that
  language. Here you install, choose and test the voice for it.
- **ONLINE VOICE**: a natural voice from KugelAudio (now called elbic), paid by use, with
  your own API key. Everything the Maestro says is then sent to KugelAudio as
  text. **Use** chooses a voice for a language,
  **Test** plays it.

## AI Boost

- **AI BOOST**: an AI service on the internet (Scaleway, Paris) that
  understands and answers voice commands. **Use AI Boost** switches it
  on. It needs an API key of your own Scaleway account, see
  **Setup Guide**.
- **Always use AI Boost**: every command goes to the AI service. Without it,
  only those that the Maestro does not understand itself.
- **Language spoken at home**: also speak a language other than English, German
  or French, and get the answers in it. The voice for that language is on the
  page **Voices**.
- **WEB SEARCH**: internet searches through Mojeek, paid by use with
  your own API key.

## AI assistants

- **Open the AI Chat**: ask questions, control your home, set up routines, or
  let the chat check the Maestro. Everything but the questions needs AI Boost.
- **Talk to Home**: a page where you type or speak a command. It shows how the
  command was understood. Voice input works in Chrome, Safari and Samsung
  Internet.
- **ARAGON CONTROL MCP**: lets an AI assistant from outside, such as
  Claude, ChatGPT or Mistral Vibe, control your home. It needs Remote Connection
  and an **Owner password**, which you type on the
  Maestro's sign-in page (it is not the password of your Claude or ChatGPT
  account). The **Setup Guide** explains each step.

To control the home from the Aragon AI Chat, none of these settings are needed.
Do not stop the service, though: AI Boost and the chat use it too.

### The start page of the AI Chat

The chat opens with examples for your home, with the names of your rooms. What
follows needs aragon-ai 2.3.39 or later.

- **Examples**: a click puts one in the text box. Change it if you like, then
  send it. The examples fit the button that opened the chat: control of the
  home, routines, or a check.
- **What can you do?**: shows at once what the chat can help you with.
- **Language**: the page uses the **Language spoken at home** (page **AI
  Boost**) if it is Arabic, Danish, Dutch, English, Estonian, Finnish, French,
  German, Icelandic, Italian, Latvian, Lithuanian, Norwegian, Polish, Spanish or
  Swedish, otherwise the language of the Maestro page. A link under the
  examples changes to the other one. You can always write in your own language,
  whatever the page shows.
- **Yellow note**: the gateway has no address or is not connected. **Check my
  installation** puts that question in the text box.
- **Buttons for answers**: when the chat asks for a room, your rooms appear as
  buttons above the text box. After the preview of a routine, the buttons are
  **Yes, save it** and **No, do not save it**. A click sends the answer at once.

Without AI Boost the chat answers everyday questions only, and its start page is
in English, German or French. After AI Boost is switched off, the chat needs a
few minutes to get ready when you open it.

## Automations

Everything that happens by itself or with one sentence:

| Card | What it is for |
| ------------- | ------------------------------ |
| **Routines in the AI Chat** | The recommended way while AI Boost is on; the card is shown only then. Describe in your own words what should happen and when, for example “At sunset, close the shutters in the living room” or “When a light goes on in the kitchen, play music there”. |
| **SUPER SCENES** | Good Morning, Good Night, I'm home, I'm leaving: several commands with one sentence. |
| **HOME AUTOMATION RULES** | Timed rules written in plain language. |
| **Presence Monitoring** | Opens the presence monitoring page. |

Super Scenes and rules keep working when you use routines.

**Super Scenes.** Each of the four buttons opens a dialog. Enter up to three voice
commands that run when you say the Super Scene, and if needed a condition, for
example daytime or nighttime. **Reset Super Scenes** brings back the original
commands of all four.

**Rules.** **Manage Rules** opens the list. Add a rule, type it in plain language
(for example “Close all shutters at 10 PM on weekends”), check it, then save it.
Rules repeat; they are not one-time actions. Rules at sunrise or sunset need the
[location](#location-and-time).

## Alarms

The alarm service sends alarms to the phones of the people you choose, through the
app Pushover. An emergency sounds again and again until somebody confirms it. The
service informs your contacts. It does not call the ambulance, the fire brigade or
the police.

| Card | What it is for |
| ------------- | ------------------------------ |
| **Alarm service** | The status and the switch **Send alarms**. **Check the settings** asks Pushover and Gmail and sends nothing; **Send a test message** and **Test an emergency** go to all contacts. |
| **Contacts** | Up to 10 people, with their Pushover user key and, for copies, their email address. Below: the name of the home and the language of the messages. |
| **Accounts** | The Pushover API token of the Maestro and, for emails, a Gmail account with an app password. The page never shows them again after you saved them. Below: other email addresses that routines may write to. |
| **What raises an alarm** | The priority of each kind of alarm: **Off**, **Normal**, **High** or **Emergency**. A change is saved at once. |
| **KNX sensors** | Sensors that raise an alarm, for example water sensors: name, group address and priority. **Read value** shows what a sensor reports now. Needs an all-KNX gateway or a [KNX interface](#knx-interface). |
| **Last alarms** | The last ten alarms and who confirmed them. |

The [Alarm Service guide](../AI_Resources/alarm-service-user-guide.md) explains every
step, also for water sensors.

## Remote access

- **REMOTE CONNECTION**: reach the Maestro from anywhere through Tailscale (sign
  up for a free Tailscale account first). **Enable Remote Connection** starts it. Other
  subnets of your network can be added, for example `192.168.9.0/24`.
- **REMOTE SUPPORT**: lets support, or an AI assistant of yours, check
  the Maestro for problems. It can only read. **Turn on for 48 hours** needs the
  owner password; **Turn off now** ends it at once. While it is on, a
  banner on every page says so.

## System

Updates, and everything about the Maestro itself:

| Card | What it does |
| ------------- | ------------------------------ |
| **Versions and updates** | Three parts, each with its own button: **Aragon** (the software of the Maestro), **Voice Application** (what happens after a command) and **Voice Assistant** (how the words are understood). Do not restart or switch off the Maestro during an update. Installing the Voice Application replaces the Aragon tab in Node-RED: save your own changes first. **Installed versions** lists all versions. |
| **System software** | Operating system, Node-RED and ZRAM (compressed memory). Only when there is a problem, or when support asks for it. |
| **Network** | The IP addresses of the Maestro, and how to open this page on another device. |
| **Node-RED** | Opens the flow editor and the dashboard, restarts or resets Node-RED, sets its password back. |
| **Logs and monitoring** | **Logfiles** downloads the log files as one ZIP file. **Netdata Dashboard** shows live charts of processor, memory and network. |
| **Restart and log out** | **Reboot Aragon** restarts the Maestro after you confirm; it takes a few minutes. **Power-off** shuts it down: wait until the red power LED (PWR) is completely off (up to 3 minutes) before you unplug it. **Log out everywhere** ends the sessions in all browsers. |

## Help

- **TROUBLESHOOT**: what to try, in order, when something does not work or
  Aragon does not understand you.
- **USE**: how to speak to Aragon (wake word, a short pause, then the
  command), and the list of voice commands with short videos.
- **Guides**: Aragon's guides and videos, stored on the Maestro and updated
  every night.
- **Installation** and **About Aragon**: setting up the Maestro, and what
  stays at home and what does not.

## How do I...?

| Task | Where |
| ------------- | ------------------------------ |
| Restart the Maestro | **System** → **Reboot Aragon**. If only voice control is stuck, first try **Recognition** → **Restart Voice App**. |
| Switch the Maestro off | **System** → **Power-off**; unplug only when the red PWR LED is off. |
| Change a satellite's wake word | **Satellites**: **Refresh Satellites**, **Settings** beside the satellite, **Wakeword**. |
| Use a new room or device by voice | Name it in the gateway, then **Gateway and devices** → **Train new words**. |
| See why a command was not understood | **Recognition** → **See what's heard**. |
| Speak another language to Aragon | **Recognition** → **Change the language**. For languages other than English, German and French: **AI Boost** → **Language spoken at home**. |
| Change the language of the page | **EN**, **DE** or **FR** at the top right. |
| Change the Maestro's voice | **Voices** → **Voice**. |
| Update Aragon | **System** → **Versions and updates**. |
| Change the type of gateway | **Gateway and devices** → **Change the type**. |
| Set the location or the time zone | **Location and time**. |
| Get the log files | **System** → **Logfiles**. |
| Make an automation | With AI Boost: **Aragon AI Chat** at the top. Without: **Automations**. |
| Get alarms on the phone | **Alarms**, see the [Alarm Service guide](../AI_Resources/alarm-service-user-guide.md). |
| Get an alarm from a water sensor or another KNX sensor | **Alarms** → **KNX sensors** → **Add a sensor**. |
| Connect the Maestro to KNX next to another gateway | **Gateway and devices** → **KNX interface**. |
| Reach the Maestro from away | **Remote access** → **Enable Remote Connection**. |
| Control the home by chat | **Aragon AI Chat** at the top (needs AI Boost). |
| See what the chat can do | **Aragon AI Chat** → **What can you do?** |
| Have the chat's start page in my language | **AI Boost** → **Language spoken at home**. |
| Control the home from Claude or ChatGPT | **AI assistants** → **ARAGON CONTROL MCP**, and its **Setup Guide**. |
| Let support or an AI assistant check the Maestro | **Remote access** → **REMOTE SUPPORT**. |
| Find the guides | **Help** → **Help and Documentation**, or doc.heyaragon.com. |
