# Aragon Alarm Service: Alarms on Your Phone

The alarm service of your Maestro sends alarms to the phones of people you
choose, for example when someone calls for help or a water sensor reports a leak.
An emergency sounds again and again until somebody confirms it.

> **Please note:** the alarm service informs your contacts. It does **not** call an
> ambulance, the fire brigade or the police, and it does not replace a
> professional emergency call service. It needs power and internet at home, and a
> phone with a connection. Test it regularly.

## Contents

- [What you need](#what-you-need)
- [What triggers an alarm](#what-triggers-an-alarm)
- [What happens in an emergency](#what-happens-in-an-emergency)
- [Setting it up](#setting-it-up)
- [All settings](#all-settings)
- [Alarms and emails from routines](#alarms-and-emails-from-routines)
- [Water and other KNX sensors](#water-and-other-knx-sensors)
- [If something does not work](#if-something-does-not-work)
- [Good to know](#good-to-know)
- [For installers](#for-installers)

## What you need

- **aragon-maestro 2.14.1** and **aragon-ai 2.3.26** or later.
- **Pushover** on the phone of every person who should be alerted, and one API
  token: see [Setting Up Pushover](pushover-setup-guide.md).
- Optional, for emails: a Gmail account with an app password, see
  [Setting Up Gmail](gmail-setup-guide.md).
- For water and other KNX sensors: your installer, see
  [Water and other KNX sensors](#water-and-other-knx-sensors).

## What triggers an alarm

| Event | Priority at first | Needed |
|--------|---|-------|
| **Help call**: someone says "help", and confirms it or does not answer | Emergency | Voice Application of 2026-12-19 or later |
| **KNX sensor**, for example water | Emergency | all-KNX gateway with the Aragon KNX service |
| **Absence**: no movement for a long time although activity was expected | High | activity monitoring set up on the Maestro |
| **Routine** with an alarm | as the routine says, otherwise High | AI Boost to create the routine |
| **Unusual sound** | Off | Sound Event Detection |

The priority decides how loud it gets:

| Priority | On the phone |
|---|---------|
| **Normal** | one message; silent during the quiet hours set in Pushover |
| **High** | one message with sound, also during the quiet hours |
| **Emergency** | repeats until somebody confirms it |
| **Off** | no alarm |

The quiet hours are a setting in Pushover. The phone's own silent mode and "Do Not
Disturb" are something else: see
[Setting Up Pushover, Step 3](pushover-setup-guide.md#step-3-make-sure-you-hear-an-emergency-at-night).

## What happens in an emergency

1. All contacts with Pushover get the alarm at the same time.
2. It sounds again until somebody confirms it, less often with time:

   | Time since the start | Sounds every |
   |---|---|
   | first 15 minutes | minute |
   | up to 45 minutes | 2 minutes |
   | up to 1 hour 30 | 3 minutes |
   | up to about 6 hours | 5 minutes |

3. To confirm, open the message in Pushover and tap **Acknowledge**. Then the alarm
   stops for everybody, and the others get the message "Confirmed by Anna."
4. If nobody confirms within about 6 hours, the alarm ends.

**Confirm only when you are taking care of it.** After that, nobody else is
called.

During a long alarm, Pushover shows up to five messages for the same alarm. Confirm
the newest one.

If emails are set up, contacts with an email address get a copy at the start, and
a second email when the alarm was confirmed or when nobody confirmed it. An alarm
cannot be confirmed by email.

## Setting it up

Open the web page of your Maestro and choose **Alarms** in the menu.

### Step 1: Enter your settings

1. **Accounts, Pushover API token:** enter the token and click **Save**.
2. **Contacts, Add a contact:** the name, the user key from Pushover and, if you like,
   an email address. Repeat this for each person.
3. **The messages:** the name of your home and the language of the alarms, then **Save**.
4. Only for emails, **Accounts, Gmail for emails:** the Gmail address and the app
   password, then **Save**.

The page never shows the token, the user keys and the app password again. It only says
that they are set. To change a contact later, click **Edit**; leave the field for the user
key empty to keep the key.

### Step 2: Switch on and check

1. Switch on **Send alarms**. After a few seconds, the status says "On, phones: 2".
2. Click **Check the settings**. This sends nothing. Every line should be green:

   - Anna: OK, devices: annas-phone
   - Ben: OK, devices: pixel
   - Gmail: OK

Do this check every time you change something.

### Step 3: Test

Tell your contacts first: **a test goes to all of them.**

1. Put one phone on silent, as it would be at night.
2. Click **Test an emergency** and confirm.
3. The phones show "Test alarm". Wait a minute: it sounds again.
4. Confirm it on one phone. The others get "Confirmed by ...".
5. Look at **Last alarms** on the page: "Confirmed by" and the name.

**Send a test message** sends one normal message, for example after you added a
contact.

Repeat the test from time to time, and when somebody has a new phone.

## All settings

| On the page | Meaning |
|---|------------|
| **Send alarms** | Off: the service sends nothing, also no emails of routines. An alarm that is already open goes on until somebody confirms it |
| **Contacts** | up to 10 people. The name is shown when they confirm, the user key is for alarms on the phone, the email address for copies. A contact needs at least one of the two |
| **Name of the home** | shown at the start of every title, useful with more than one home. Can stay empty |
| **Language of the messages** | English, German or French. It is separate from the language of the page |
| **Pushover API token** | identifies your Maestro as the sender. One for the home |
| **Gmail for emails** | the account that sends the copies of the alarms and the emails of routines. Can stay empty |
| **What raises an alarm** | the priority of each kind of alarm, see [What triggers an alarm](#what-triggers-an-alarm). **Routine** is an alarm of a routine that does not name a priority. A change is saved at once |

At least one contact needs a user key. Email alone raises no alarm on a phone, and
nobody could confirm it.

Use each person's own user key, not a Pushover group key: then you see who
confirmed.

## Alarms and emails from routines

In the Aragon chat you can create routines that send an alarm or an email:

- "When the freezer in the cellar goes above -10 degrees for 30 minutes, send an
  alarm 'The freezer is getting warm'."
- "Every day at 6:00, send an email to anna@example.com with a report of any issues
  on the Aragon system."

An alarm goes to all contacts. An email goes only to the email address of a contact,
or to an address that your installer added, see [For installers](#for-installers).
More examples: [Aragon Routines](routines-user-guide.md#alarms-to-phones).

- The same routine raises no second alarm within 10 minutes.
- Routines can send up to 10 emails an hour.

## Water and other KNX sensors

A KNX sensor can raise an alarm in two ways. Use only one of them for each sensor,
otherwise every alarm comes twice.

- **A routine** (see above), when Aragon knows the sensor from the gateway.
- **The settings file on the Maestro**, with an all-KNX gateway. This is the safer
  choice: it also notices a leak that began while the Maestro was restarting. The page
  has no fields for these sensors yet, it only shows how many there are. Your installer
  enters them, see [For installers](#for-installers).

A sensor in the settings file raises one alarm until it is back to normal. Going back to
normal does not stop an alarm that nobody has confirmed: somebody should have a look.

Test each sensor for real, for example with a damp cloth on the water sensor.

## If something does not work

Look at the status at the top of the page **Alarms** and click **Check the settings**. The
tile **Alarms** on the **Overview** shows the same status: it is yellow when alarms are
switched on but cannot be sent, or when nobody has confirmed an open alarm yet.

| What you see | What to do |
|------|---------|
| "No alarms on the phones: the Pushover API token is missing" or "... no contact has a user key" | enter them |
| "Pushover refuses the user key ..." next to a contact | the user key is wrong, or the person has no active device in Pushover |
| "Pushover refuses the API token" | enter the API token again. It is on the page of your application at pushover.net, the user key is another code |
| "Google refuses the address or the app password" | create a new app password. It stops working when the Google password was changed |
| "Alarms are sent, but emails are not" | check the Gmail settings |
| "The alarm service is not running" | restart the Maestro. If it stays, contact support |
| "The settings file on the Maestro has a mistake" | the file was changed by hand: ask your installer to correct it |
| Everything OK, but the phone is silent | see [Setting Up Pushover, Step 3](pushover-setup-guide.md#step-3-make-sure-you-hear-an-emergency-at-night) |
| Everything OK, but no message at all | check in Pushover that the phone is active and the trial has not ended |
| Every alarm comes twice | your Pushover codes are also in the Node-RED flow (tab HOOKS, node "Token & Key"): remove them there. Or a sensor is in a routine and in the settings file |
| The email does not arrive | look in the spam folder |

The system report in the Aragon chat also shows when something is wrong with the alarm
service ("Is everything OK with the Maestro?"). If your daily report by email stops
coming, ask there.

## Good to know

- **No internet at home:** the Maestro keeps trying for a day. The message shows when
  the event happened, not only when it arrived.
- **Restart of the Maestro:** an open alarm continues afterwards.
- **A sensor that is broken or has no connection raises no alarm.**
- **Your data:** the name of the home, the room and the event go through Pushover, and
  with email through Google. Tell your contacts that you entered their data.
- **Your codes** are stored on the Maestro in a file that only root can read.
- **Turning it off:** switch off **Send alarms**.

## For installers

The page saves its settings in `/etc/aragon-alarm/config.json`. Two things are only in
this file: KNX sensors and extra addresses for the emails of routines. Set up the page
first, then log in to the Maestro as root and open the file:

```
nano /etc/aragon-alarm/config.json
```

**KNX sensors** (all-KNX gateway with the Aragon KNX service): one entry for each sensor
under `knx`:

```json
"knx": [
  {
    "address": "1/2/3",
    "name": "Water sensor kitchen",
    "alarm_value": true,
    "priority": "emergency"
  },
  {
    "address": "1/2/4",
    "name": "Water sensor cellar",
    "alarm_value": true,
    "priority": "emergency"
  }
]
```

- `address`: the group address on which the sensor reports, from ETS.
- `name`: shown in the alarm, for example "Water sensor kitchen reports an alarm."
- `alarm_value`: `true` if the sensor sends 1 in an alarm, `false` if it sends 0.
- `priority`: `off`, `normal`, `high` or `emergency`.

**Addresses for routines only:** `"email_only": ["service@example.com"]`. Routines may write
to them, but they get no copies of the alarms.

Every text stands in quotation marks. There is a comma between two entries, but none
after the last one. Save with **Ctrl+O** and **Enter**, close with **Ctrl+X**. The
settings apply within seconds. Then open the page **Alarms** and check that it shows no
mistake: with a mistake in the file, the service uses the last correct settings only
until the next restart, and the Maestro restarts every night. After that, no alarms are
sent.

Do not copy the file into emails or chats: it holds the codes.

For support, also as root:

```
cd /opt/aragon-maestro/aragon-alarm
venv/bin/python alarm_cmd.py check
venv/bin/python alarm_cmd.py list
venv/bin/python alarm_cmd.py report anna@example.com
systemctl status aragon-alarm
journalctl -u aragon-alarm -n 50
```

`check` and `list` show the same as the page. `report` sends the system report without a
routine; it arrives within one to three minutes. Add `detailed` at the end for the report
with every check.
