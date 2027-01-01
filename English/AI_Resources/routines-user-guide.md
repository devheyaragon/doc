# Aragon Routines: Automations Made in the Chat

Aragon Routines let you set up automations for your home by describing them in
the Aragon chat on your Maestro, in your own words:

- "Every workday at 6:45, turn on the light in the kitchen."
- "At sunset, close the shutters in the living room."
- "When the front door opens after 22:00, say 'The front door is open' in the bedroom."

The chat turns your request into a routine, checks it, shows you what it will
do, and saves it only after you agree. The routine then runs on the Maestro
itself, day and night, whether the chat is open or not. Running a routine does not use AI Boost.

This first version of the guide covers the Aragon chat on your Maestro with
AI Boost. Routines need aragon-ai 2.3.6 or later; dates and waits between actions need 2.3.14 or later.
Help call, question-answer and sound event triggers need aragon-ai 2.3.15 and the Voice Application of
2026-12-19 or later. Questions and sentences for the AI need aragon-ai 2.3.16 and the Voice Application
of 2026-12-20 or later. Day and night conditions, and the chat asking when the time or the devices are
missing, need aragon-ai 2.3.19 or later. The wake word as a trigger, "any window is open" and naming the
open windows need aragon-ai 2.3.22; waiting until the conversation is over also needs the Voice Application of
2026-12-24 or later. Setting a device back to how it was before needs aragon-ai 2.3.23. Random times,
periods, counting and waits of more than one hour need aragon-ai 2.3.25. Alarms to phones and emails need
aragon-ai 2.3.26 and aragon-maestro 2.11.0. KNX group addresses with a gateway that is not all-KNX need
aragon-ai 2.3.32 and aragon-maestro 2.15.1. Any light of a room as a trigger needs aragon-ai 2.3.38 and
aragon-maestro 2.16.0. The buttons for saving need aragon-ai 2.3.39.

## Contents

- [What you need](#what-you-need)
- [Making a routine](#making-a-routine)
  - [How to start](#how-to-start)
  - [Your language](#your-language)
- [What a routine is made of](#what-a-routine-is-made-of)
- [Examples by use case](#examples-by-use-case)
  - [At a time of day](#at-a-time-of-day)
  - [For a period, or at a random time](#for-a-period-or-at-a-random-time)
  - [At sunrise, sunset, dawn, noon or dusk](#at-sunrise-sunset-dawn-noon-or-dusk)
  - [When a device changes](#when-a-device-changes)
  - [When any light in a room goes on or off](#when-any-light-in-a-room-goes-on-or-off)
  - [When a value crosses a level](#when-a-value-crosses-a-level)
  - [When a KNX group address receives a value (for installers)](#when-a-knx-group-address-receives-a-value-for-installers)
  - [On a spoken phrase of your own](#on-a-spoken-phrase-of-your-own)
  - [While you talk to Aragon (wake word)](#while-you-talk-to-aragon-wake-word)
  - [Back to how it was before](#back-to-how-it-was-before)
  - [Only when a condition holds](#only-when-a-condition-holds)
  - [If any window is open, and which ones](#if-any-window-is-open-and-which-ones)
  - [Counting how often something happens](#counting-how-often-something-happens)
  - [With a delay, once a day, or not too often](#with-a-delay-once-a-day-or-not-too-often)
  - [After a help call](#after-a-help-call)
  - [Asking a question](#asking-a-question)
  - [The weather, a look-up or the news](#the-weather-a-look-up-or-the-news)
  - [On a sound event](#on-a-sound-event)
  - [What a routine can do](#what-a-routine-can-do)
- [Examples to try](#examples-to-try)
  - [Morning and evening](#morning-and-evening)
  - [Just once or on a few dates](#just-once-or-on-a-few-dates)
  - [Lights, shutters and climate](#lights-shutters-and-climate)
  - [Doors, windows and presence](#doors-windows-and-presence)
  - [Help call and care](#help-call-and-care)
  - [Alarms to phones](#alarms-to-phones)
  - [Emails](#emails)
  - [Questions for the AI (AI Boost)](#questions-for-the-ai-ai-boost)
  - [Sounds (Sound Event Detection)](#sounds-sound-event-detection)
  - [Waits and delays](#waits-and-delays)
  - [For installers (group addresses)](#for-installers-group-addresses)
- [Managing your routines](#managing-your-routines)
- [Warnings in the preview](#warnings-in-the-preview)
- [Built-in safety](#built-in-safety)
- [Not possible yet](#not-possible-yet)
- [Good to know](#good-to-know)

## What you need

- **AI Boost set up and turned on** on your Maestro. If you have not set it up
  yet, see [Setting Up AI Boost](cloud-ai-server-setup-guide.md).
- **Your rooms, devices and satellites configured** on the Maestro page. A
  routine can only use what the Maestro knows.
- For routines that react to **devices or KNX values** (a light being switched,
  a temperature, a window contact): an all-KNX gateway with the Aragon KNX
  service. Routines that run at a time, at sunrise or sunset, or on a spoken
  phrase work with every gateway.
- For routines on a **KNX group address** with another gateway: a **KNX interface**, set
  up on the Maestro page under **Gateway and devices**.

## Making a routine

1. Open the chat with **Aragon AI Chat** at the top of the Maestro page.
   **Aragon Routines** is already on in every new chat.
2. Describe what should happen, when, and where. Name the room, the device and
   the satellite the way they are named on the Maestro page.
3. The chat looks up your rooms, devices and satellites, checks every command
   with the Maestro, and shows you a **preview**: when the routine runs, what it
   does, and any warnings.
4. Read the preview. If something is not right, say so ("make it 7:00 instead",
   "only on weekdays"). The chat changes the routine and shows a new preview.
5. When it is right, click **Yes, save it** above the text box, or answer
   **yes**, in any language ("yes", "ja", "oui", "sí"...). Only then is the
   routine saved, and it is active at once.

The chat shows you the preview before it saves a routine. It saves at once
only if your request already says so, for example "... and save it directly".

### How to start

A request that says when something should happen ("every day at 7:00", "when
I say ...", "in 10 minutes") becomes a routine without anything more. A
request that the chat could carry out right away is carried out right away:
"Turn on the light in the kitchen and say good morning" switches the light on
now. To be sure you get a routine, start with "Make a routine:" or "Create a
routine that ...":

- "Make a routine: when I say 'good morning', turn on the light in the kitchen
  and say 'good morning'."
- "Create a routine that turns off the lights everywhere every day at 23:00."
- In other languages too: "Skapa en rutin: ...", "Crea una rutina: ...",
  "Maak een routine: ...".

If the request leaves out when or which devices, the chat asks before it
prepares a routine, instead of choosing for you. "Turn on the lights in the
morning" gets a question: at what time, on which days, and which lights.
Morning and evening are always asked, because they follow your day, not the
sun. "At night" and "when it is dark" need no question (see
[Only when a condition holds](#only-when-a-condition-holds)).

### Your language

You can write in any language that AI Boost supports. The chat answers in your
language. Commands that the routine sends to the Maestro are translated into
the Maestro's own language and checked before the routine is saved.

Texts that the routine **speaks** keep your own words. They are spoken with the
voice for that language, when the Maestro has one: the Maestro's own voices
(English, German, French) and the voice of the language spoken at home (on
the page Voices). If there is no voice for the language of the text, the
preview warns you, and the text would be read with the English voice. You can
then write the text in a language that has a voice, or set that language as
the language spoken at home.

All of these make a routine, each in its own language:

- "Skapa en rutin: varje vardag kl. 6:45, tänd lampan i köket." (Swedish)
- "Todos los días a las 7:00, abre las persianas del dormitorio." (Spanish)
- "Maak een routine: als ik 'goedenacht' zeg, doe alle lichten uit." (Dutch)
- "Quando la porta d'ingresso si apre dopo le 22:00, accendi la luce nel
  corridoio." (Italian)

## What a routine is made of

Each routine has:

| Part | What it is | Examples |
| --- | --- | --- |
| **One trigger** | What starts it | a time or a random time (every week, for a period, or on dates you name), sunrise or sunset, a device changing, a value crossing a level, a spoken phrase, the wake word, the answer to a help call, the answer to a question, a sound event |
| **Conditions** (optional) | What must also be true when it starts | only between 22:00 and 06:00; only at night (between sunset and sunrise); only if the shutter is open; only if any window is open |
| **Options** (optional) | How it runs | wait 10 minutes first; at most once a day; at least an hour between runs |
| **Actions** (one or more) | What it does | a Maestro command, a spoken message, a yes/no question, a sentence for the AI (the weather, a look-up), a KNX value, a wait between actions, counting |

## Examples by use case

The examples use rooms and devices such as "Living Room" or "Sofa". Use your
own names.

### At a time of day

- "Every day at 7:00, open the shutters in the bedroom."
- "Every workday at 6:45, turn on the light in the kitchen."
- "On Saturday and Sunday at 9:00, open all the shutters."
- "Every day at 23:00, turn off the lights everywhere."

Days can be every day, workdays (Monday to Friday) or any days of the week you
name.

- "Tomorrow at 8:00, open the shutters in the bedroom."
- "On 22 and 24 December at 17:00, turn on the garden lights."
- "In 10 minutes, turn off the light in the office."

Instead of days of the week, a routine can run on dates you name (up to 31,
within the next year): once, or on a few dates. This works with sunrise and
sunset too. For "on at 17:00 and off at 23:00" the chat makes two routines with
the same dates. Before saving, the chat asks what should happen after the last
date: the routine can delete itself, or stay in the list as finished. A
finished routine is paused; give it new dates to use it again, or delete it.

### For a period, or at a random time

- "For the next two weeks, turn on the living room lights between 17:00 and
  19:00 every day. Turn off the lights 3 hours later."
- "Until 15 January, close the shutters at sunset every day."
- "On workdays from 1 to 26 February at 6:30, turn on the light in the kitchen."

"Between 17:00 and 19:00" means once a day at a random time, a new one every
day. This makes the house look lived in while you are away. The window must be
within one day. If you mean "on at 17:00 and off at 19:00", say it like that.

"3 hours later" counts from the random time. If you pause or delete the routine
during these 3 hours, the lights stay on.

A period can cover every day or the weekdays you name. The first and the last
day are included, and the preview shows both dates. After the last day, the
routine deletes itself or stays in the list as finished, as you choose.

### At sunrise, sunset, dawn, noon or dusk

- "Every day at sunset, close the shutters in the living room."
- "30 minutes after sunrise, say 'Good morning, time to get up' on the bedroom
  satellite."
- "15 minutes before sunset, turn on the garden light."
- "On workdays at sunrise, open the shutters in the kitchen, but not before
  6:00 and not after 7:30."

The times of the sun are worked out each day for the location stored on your
Maestro. "Not before" and "not after" keep a sun routine inside the hours you
want, for example in summer and winter.

### When a device changes

- "When the Sofa light in the living room is turned on, say 'Light on' on the
  living room satellite."
- "When the shutter in the office goes down, turn off the desk light."
- "When the light in the hallway is switched on at the wall, turn on the light
  on the stairs."

"At the wall" (switched by hand) means the routine reacts only to the push
button or switch, not to voice commands, apps or other automations. Without it,
the routine reacts to every change.

A restart of the Maestro is not a change: when the window was open before and is still
open afterwards, "When the window opens, ..." does not run again.

### When any light in a room goes on or off

- "When a light goes on in the kitchen, play music there."
- "When all lights in the kitchen are off, stop the music."
- "When a light goes on in the hallway after 23:00, say 'Somebody is up' in the
  bedroom."

You do not name a lamp: every light and dimmer of the room counts, whoever
switches it. Lights added to the room later are included. The preview names the
lights it finds.

- **A light goes on**: the routine runs once, for the first light. A second light
  or dimming does not run it again. It is ready again when all lights of the
  room are off.
- **All lights are off**: the routine runs once, when the last light goes off.
- "At the wall" works here too: then only a light switched by hand counts.
- A restart of the Maestro while a light is on does not run the routine.
- A socket does not count as a light, even with a lamp plugged in. The installer can set
  the type of that device to light.

This needs an all-KNX gateway. For a single lamp, name it ("When the Sofa light
is turned on, ...").

### When a value crosses a level

For sensors and dimmers: temperature, brightness, wind, a dimmer's level.

- "When the living room temperature goes above 26 degrees, close the shutters
  in the living room."
- "When the outdoor brightness drops below 50 lux for 5 minutes, turn on the
  light in the hallway."
- "When the wind speed goes above 10 m/s, raise the awning."

A level routine runs once when the value crosses the level, and is ready again
after the value has gone back (you can name the level at which it re-arms, for
example "and again only after it has dropped below 24 degrees"). "For 5
minutes" means the value must stay over the level that long first.

### When a KNX group address receives a value (for installers)

- "When group address 1/5/4 receives 1, turn on the light in the office."
- "When 3/1/10 goes above 800, close all the shutters."

Use a group address only for something that is not a device of the house, such
as a wall button or a central address. For a lamp, a blind or another device,
describe the device instead ("When the Sofa light is turned on, ..."): the chat
watches the device itself and does not need an address. The chat asks for the
group address and its data point type; the installer finds them in the ETS
project. An on/off address needs aragon-ai 2.3.8 or later.

"Receives" means that a value is sent to the address, also when it is the same value as
before. When the address is only read, for example with **Read value** on the page
**Alarms**, the routine does not run.

With a gateway that is not all-KNX, this needs a KNX interface, see
[What you need](#what-you-need).

### On a spoken phrase of your own

- "When I say 'movie night', close the shutters in the living room and set
  the Sofa light to 20 percent."
- "When someone says 'good night', turn off all the lights and say 'Sleep well'
  on the satellite that heard it."

Say the phrase as a whole sentence, the way you wrote it. If the phrase is
also an ordinary Maestro command, the Maestro carries out the command and the
routine runs as well. A spoken reply can go to the satellite that heard the
phrase.

### While you talk to Aragon (wake word)

A routine can start as soon as a satellite hears the wake word, before you say
the command, and wait until the conversation is over:

- "When the wake word is heard in the living room and the fan is on, turn off
  the fan, wait until the conversation is over and turn it on again."

The conversation is over when the answer has been spoken, also when AI Boost
needs a few seconds for it, or when nothing more will be said. After a command
without a spoken answer this takes a few seconds. The routine waits at most one
minute, or up to 10 minutes if you ask for it.

Without a satellite in the request, the routine starts on every satellite. In
the example, "and the fan is on" keeps the routine from turning on a fan that
was off.

### Back to how it was before

A routine can remember how a device was and set it back later: the brightness
of a dimmer, the position of a shutter, the target temperature, or on and off.

- "When the wake word is heard in the living room, dim the table light to 10
  percent while I talk to Aragon, then set it back to how it was before."
- "When the window in the living room opens, set the heating there to 7
  degrees. When it closes, set the heating back to how it was before."

The second example becomes two routines that belong together: keep or delete
both.

If you or something else changes the device in the meantime, it stays as it is
now: a light you turn off while talking stays off.

Heating is always set back to the remembered temperature, so that a room does
not stay cold by mistake. This also replaces a temperature that someone sets
while the window is open: set the temperature you want after closing it.

You can ask for the other behaviour in the request; the preview says which one
applies.

This works for KNX devices in the Maestro's device list, not for music, scenes
or a TV.

### Only when a condition holds

- "When the front door opens between 22:00 and 6:00, turn on the light in the
  hallway."
- "At 8:00, open the shutters in the bedroom, but only if the window contact
  is closed."
- "When the front door opens at night, turn on the light in the hallway."
- "When the motion sensor in the hallway sees someone and it is dark, set the
  hallway light to 20 percent."

All conditions must hold when the trigger happens.

"At night" and "when it is dark" mean between sunset and sunrise; "during the
day" means between sunrise and sunset. The times of the sun are worked out each
day for the location stored on your Maestro, so the night is longer in winter
than in summer. For darker edges, say "after dusk" or "when it is completely
dark": the night is then between dusk and dawn. You can also move both edges:
"at night, starting 30 minutes after sunset" starts the night 30 minutes after
sunset and ends it 30 minutes before sunrise (up to 2 hours). The preview names
the edges, for example "only at night, between sunset and sunrise".

"Dark in the room" uses a brightness sensor in that room, if the Maestro has
one. The daytime and nighttime of Super Scenes are fixed times set on the
Maestro page; a routine's day and night follow the sun.

### If any window is open, and which ones

A condition can look at several devices and hold when at least one of them is
in a state. A spoken text can name the ones that are:

- "When the front door opens and any window is open, say in the hallway which
  windows are open."
- "Every day at 22:00, say in the living room which lights are still on. If
  none is on, say 'All lights are off.'"

The routine then says, for example, "Still open: the kitchen window, the
bathroom window and the balcony door." Without a text for "none", nothing is
said when none is open.

The chat chooses the devices by their names on the Maestro page and writes how
they are spoken, in the language of the text. The preview lists them: check
that all your windows are there. A window added later is not included until you
change the routine. This needs window or door contacts that the Maestro knows;
if there are none, the chat says so.

### Counting how often something happens

- "Count how often the front door opens each day, and tell me at 21:00 in the
  living room."

The chat makes two routines that belong together: one counts, the other says the
number, for example "Front door openings today: 5." Keep or delete both.

The count starts at 0 again every midnight. Counts for a week or a month are not
possible.

### With a delay, once a day, or not too often

- "If the Sofa light is turned on between 22:00 and 6:00, turn it off again
  after 10 minutes."
- "When the bathroom light goes on, turn on the fan 2 minutes later, but not if
  the light has been turned off again by then."
- "When the hallway motion sensor triggers, turn on the hallway light, at most
  once a day."
- "When the doorbell is pressed, say 'Someone is at the door' on all
  satellites, at most once every 5 minutes."

After a delay, the conditions are checked again before the routine acts.

### After a help call

A help call starts when someone says "help" to a satellite: the Maestro asks
"Should I call for help now?". A routine can start on the answer:

- "When a help call is answered No, wait 10 minutes and say 'I hope all is
  still well. If you need anything, just call for help' on the satellite that
  asked."
- "When a help call is answered Yes, turn on all the lights."
- "When a help call gets no answer, turn on the light in the hallway."
- "When help is being called, open the shutters in the bedroom."

"The satellite that asked" is the satellite where the help call was started.
A routine starts on the help call; it does not replace it: the help call
itself works as before.

### Asking a question

A routine can ask a yes or no question on a satellite and say something after
the answer:

- "Every evening at 20:00, ask in the kitchen 'Have you taken your medicine?'.
  If yes, say 'Good.', if no, say 'Please take it now.', if nobody answers,
  say 'Don't forget your medicine.'"
- "Every workday at 7:30, ask in the hallway 'Have you got your keys?'. If no,
  say 'They are on the shelf.'"

All of this is one routine. Without a text for an answer, nothing is said after
that answer. The person answers with yes or no; with AI Boost also in the
language spoken at home, and a longer reply such as "Yes, I have" counts too.
If nobody answers within about 10 seconds, the question counts as not
answered.

To do something other than speak after an answer, such as switching a light,
the chat makes a second routine that starts on that answer:

- "If the answer to the medicine question is No, turn on the light in the
  kitchen."

The question is spoken with the voice of the language spoken at home (else the
Maestro's own voice), so write it in that language; the preview warns if it is
not.

### The weather, a look-up or the news

A routine can say a sentence to the Maestro as if you had said it on a
satellite. The answer is spoken there:

- "When I say 'Good morning', turn on the lights in the kitchen, say 'Good
  morning' and then read today's weather forecast."
- "Every day at 7:00, tell me the weather forecast for today on the bedroom
  satellite."
- "Every Sunday at 10:00, ask the Maestro for the latest news on the kitchen
  satellite."

This works with AI Boost for everything you can ask by voice: the weather, a
look-up, the news, a calculation, or a command in the language spoken at home.
Without AI Boost only the Maestro's own commands work; the preview says so.

### On a sound event

With Sound Event Detection turned on, a routine can start when the Maestro
hears an alert (a smoke alarm, a siren), a human sound, a household sound or an
animal:

- "When an alert sound is heard, say 'An alarm is sounding' on all satellites."
- "When a dog barks for a while, turn on the light in the garden."

Sound events are for the whole house: a routine cannot answer "on the
satellite that heard it" for a sound.

### What a routine can do

- **Any Maestro command**: lights, dimmers, shutters, scenes, heating, music,
  as you would say it to the Maestro. "Turn off the lights everywhere", "Set
  the heating in the office to 21 degrees", "Start the scene Evening".
- **Several actions in order**: "close the shutters, then dim the light to 30
  percent".
- **All rooms except some**: "Close the shutters in every room except the
  bedroom."
- **Speak a message**: on one satellite, on the satellite that heard a spoken
  phrase or asked the help call question, or on all satellites.
- **Ask a yes or no question** on a satellite, with what to say after yes, no or
  no answer (see [Asking a question](#asking-a-question)).
- **Say a sentence to the Maestro** as if it were spoken on a satellite, with
  the answer spoken there: the weather, a look-up, the news (see [The weather, a look-up or the news](#the-weather-a-look-up-or-the-news); AI Boost).
- **Write a KNX value** to a device, by device and command. Writing to a
  group address directly is possible in this chat only, for installers.
- **Wait between actions**: "turn on the light in the hallway, wait 5 minutes,
  turn it off". All waits of a routine together last at most 12 hours. If the
  Maestro restarts during a wait, the routine goes on afterwards. A routine can
  also wait until the conversation on a satellite is over (see
  [While you talk to Aragon (wake word)](#while-you-talk-to-aragon-wake-word)). The chat
  itself cannot wait: for "turn on the light, wait 5 seconds, turn it off" it
  turns the light on and offers a routine for the rest.

## Examples to try

Ready-to-say requests to copy into the chat. Use your own room, device and
satellite names. Each example says what it needs, if more than a usual Maestro.

### Morning and evening

- "Every workday at 6:30, open the shutters in the bedroom and say 'Good
  morning, time to get up' on the bedroom satellite."
- "On Saturday and Sunday at 9:00, open all the shutters."
- "Every day at sunset, close the shutters everywhere except in the office."
- "Every day at 23:30, turn off the lights everywhere."
- "When I say 'Good morning', open the shutters in the bedroom, turn on the
  light in the kitchen and read today's weather forecast." (AI Boost)
- "Make a routine: when I say 'Good night', turn off all the lights, close all
  the shutters and say 'Sleep well' on the satellite that heard it."
- "Todos los días laborables a las 6:30, abre las persianas del dormitorio."
  (in Spanish)

### Just once or on a few dates

- "In 20 minutes, turn off the light in the children's room."
- "Tomorrow at 6:00, say 'Remember the flight at 9' on the bedroom satellite."
- "On 24, 25 and 26 December at 16:00, turn on the garden lights, and at
  23:00 turn them off." (two routines with the same dates)
- "Every day from 1 to 7 January at 8:00, set the heating in the guest room to
  21 degrees." (heating control)
- "While we are away until 9 January, turn on the light in the office between
  18:00 and 20:00 every day, and turn it off 2 hours later." (random time)

### Lights, shutters and climate

- "When the Sofa light is turned on at the wall after 22:00, dim it to 30
  percent."
- "When the light in the hallway is turned on, turn it off again after 5
  minutes."
- "When a light goes on in the kitchen between 6:00 and 9:00, play the radio
  there."
- "When the Sofa light is turned on at night, turn it off again after an
  hour."
- "When the living room temperature goes above 26 degrees, close the shutters
  in the living room." (temperature sensor)
- "When the wind goes above 10 m/s, raise the awning, at most once every hour."
  (weather station)
- "When the outdoor brightness drops below 30 lux, turn on the garden light."
  (brightness sensor)

### Doors, windows and presence

- "When the front door opens between 22:00 and 6:00, turn on the light in the
  hallway and say 'The front door is open' in the bedroom." (door contact)
- "When the presence sensor in the hallway sees someone between 18:00 and 6:00, turn on
  the light in the hallway, and turn it off again 3 minutes later."
  (presence sensor)
- "At 22:00, if the window in the bathroom is still open, say 'The bathroom
  window is open' in the living room." (window contact)
- "When the front door opens and it is dark, turn on the light in the hallway
  and in the driveway." (door contact)
- "At 22:30, if any window is open, say in the bedroom which windows are open."
  (window contacts)
- "When the window in the office opens, set the heating there to 7 degrees; when
  it closes, set it back to how it was before." (window contact, thermostat)

### Help call and care

- "When a help call is answered No, wait 10 minutes and say 'I hope all is
  still well' on the satellite that asked."
- "When a help call is answered Yes, turn on the lights in the whole house."
- "Every evening at 20:00, ask in the living room 'Have you taken your
  medicine?'. If yes, say 'Good.', if no, say 'Please take it now.', if nobody
  answers, say 'Don't forget your medicine.'"
- "Every day at 15:00, ask in the kitchen 'Have you had something to drink?'.
  If no, say 'Please have a glass of water.'"
- "Skapa en rutin: fråga varje kväll kl. 20 i köket 'Har du tagit din
  medicin?'. Om ja, säg 'Bra.', om nej, säg 'Ta den nu.'" (in Swedish; the
  texts are spoken in Swedish, so Swedish must be the language spoken at home)
- "If nobody answers the medicine question, say 'Remember your evening
  medicine' on all satellites."

### Alarms to phones

These need the alarm service to be set up with your contacts, on the page **Alarms** of the
Maestro: see
[Aragon Alarm Service](alarm-service-user-guide.md).

- "When the water sensor in the kitchen detects water, send an emergency alarm
  'Water leak in the kitchen'." (water sensor on KNX) An emergency alarm
  repeats on the phones until somebody confirms it.
- "When the freezer in the cellar goes above -10 degrees for 30 minutes, send
  an alarm 'The freezer is getting warm'." (temperature sensor)

### Emails

These need Gmail to be set up on the page **Alarms** of the Maestro. A routine can only write
to the email address of a contact there, or to an address under **Emails of routines**: see
[Aragon Alarm Service](alarm-service-user-guide.md#alarms-and-emails-from-routines).

- "Every day at 6:00, send an email to anna@example.com with a report of any
  issues on the Aragon system." You get a short summary, also when there are no
  issues: when no email comes, look at the Maestro or its internet connection.
- "Every Monday at 6:00, send a detailed technical report of the Aragon system to
  service@example.com." The detailed report lists every check.
- "On December 31 at 18:00, send an email to anna@example.com: 'Remember to
  switch off the pump'."

### Questions for the AI (AI Boost)

- "Every day at 7:00, read the weather forecast for today on the kitchen
  satellite."
- "When I say 'What's new', tell me the latest news on the satellite that heard
  it."
- "Every Friday at 17:00, ask the Maestro what the weather will be like at the
  weekend, on the living room satellite."

### Sounds (Sound Event Detection)

- "When an alert sound is heard, turn on all the lights and say 'An alarm is
  sounding' on all satellites."
- "When a dog barks for a while between 23:00 and 6:00, turn on the light in
  the garden."

### Waits and delays

- "When the doorbell is pressed, say 'Someone is at the door' on all
  satellites, at most once every 5 minutes." (doorbell on KNX)
- "When the bathroom light goes on, turn on the fan 2 minutes later, but not if
  the light has been turned off again by then."
- "Turn on the light on the terrace, wait 10 minutes, then turn it off."

### For installers (group addresses)

- "When group address 1/5/4 receives 1, turn on the light in the office."
- "When 3/1/10 goes above 800, close all the shutters."

## Managing your routines

Ask the chat in your own words:

- "Which routines do I have?"
- "Show me the routine 'Morning shutters'."
- "Change the morning routine to 7:15."
- "Pause the sunset routine while we are on holiday." / "Resume it."
- "Delete the routine 'Movie night'."

A delete is final: the Maestro keeps no copy. To have the routine again,
describe it once more.

A change goes through the same preview and "yes" as a new routine.

## Warnings in the preview

- **Other automations on the same devices**: for example a Super Scene that
  also switches these lights. Both keep running; the warning tells you they may
  meet. A Super Scene set to "Never" is not counted.
- **A routine that only speaks after an answer**: put the text in the question
  itself (one routine).
- **A fixed wait after the wake word**: the preview suggests waiting until the
  conversation is over instead, because a longer question would take more time
  than the fixed wait. It also warns when the routine would speak while you are
  about to say the command.
- **Nothing says the counter yet**, or nothing counts it yet: the second of two
  routines that belong together is still missing. If you save both, all is well.
- **Nothing sets the device back yet**, or nothing remembers it yet: the second
  of two routines that belong together is still missing. If you save both, all
  is well.
- **No light reports its state**, or **the lights do not say whether they are on**: a routine
  on any light of a room cannot run here and is not saved. It needs an all-KNX gateway and
  aragon-maestro 2.16.0 or later.
- **Lights without a status address** (for installers): they are seen only when they are
  switched through their own group address, not through a central function or a scene. Add
  the status address to the KNX device list.
- **KNX is not connected**: a routine on a group address or on the lights of a room does not run until it is. With a
  gateway that is not all-KNX, set up the KNX interface first, see
  [What you need](#what-you-need).
- **An older Voice Application**: waiting until the conversation is over then
  always takes the full time. Update it on the Maestro page.
- **A sentence for the AI while AI Boost is off**: only the Maestro's own
  commands would work.
- **A question not in the language spoken at home**: it is read with that
  language's voice; write it in that language.
- **No voice for the language of a spoken text**: see "Your language" above.
- **"Every satellite"**: the routine speaks on the satellites known when it is
  saved; a satellite added later is not included until you change the routine.
- **A satellite or device the Maestro does not know**: the routine is not saved
  until this is fixed. Check the name on the Maestro page.
- **A command the Maestro only partly understands**: the chat rephrases it and
  checks again. It saves only commands the Maestro understands completely.

## Built-in safety

- **Preview and yes**: nothing is saved without your answer to the preview.
- **No echo**: for 10 seconds after acting, a routine ignores changes to the
  devices it switched itself, so it does not start itself again.
- **Fuse**: a routine that runs more than 10 times within 10 minutes (for
  example two routines starting each other) is paused. The chat shows it as
  paused; "Resume the routine ..." starts it again after you fixed the cause.
- **Only what the Maestro knows**: routines use your configured rooms,
  devices and satellites, and commands the Maestro understands.

## Not possible yet

- More than one trigger in one routine: make two routines.
- Weather forecasts and public holidays as triggers or conditions. A routine
  can read the forecast aloud (see [The weather, a look-up or the news](#the-weather-a-look-up-or-the-news)).
- Changing Super Scenes or older rules made with ha-rules. A routine can start a
  Super Scene by its voice command.
- Reports by email about the house, for example energy use or temperatures.

The chat says so when you ask for something a routine cannot do, instead of
building something close.

## Good to know

- **Where routines live**: each routine is a tab named "Routine: ..." in the
  Maestro's Node-RED. Make changes through the chat, not in Node-RED: a tab
  changed by hand is no longer updated by the chat. If you have the Node-RED
  editor open while a routine is saved, reload it before you deploy anything
  yourself.
- **Updates**: when an Aragon update improves the routine building blocks,
  your routines are rebuilt automatically from what you agreed to. They also
  come back by themselves after the Aragon flows were installed again.
- **Costs**: making and changing routines uses AI Boost, like every chat
  message. Running a routine does not use AI Boost.
- **The chat without routines**: open **MCP Servers**, turn **Aragon Routines**
  off and start a **New chat**. Opening the chat from the Maestro page turns it
  on again.
