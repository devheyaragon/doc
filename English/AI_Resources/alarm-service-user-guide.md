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
- [Water and other KNX sensors](#water-and-other-knx-sensors)
- [Alarms and emails from routines](#alarms-and-emails-from-routines)
- [If something does not work](#if-something-does-not-work)
- [Good to know](#good-to-know)

## What you need

- **aragon-maestro 2.11.0** and **aragon-ai 2.3.26** or later.
- **Pushover** on the phone of every person who should be alerted, and one API
  token: see [Setting Up Pushover](pushover-setup-guide.md).
- Optional, for emails: a Gmail account with an app password, see
  [Setting Up Gmail](gmail-setup-guide.md).
- **Access to the Maestro as root.** The alarm service has no page in the Maestro's
  web interface yet. For now, it is set up in a file on the Maestro. If you are
  not familiar with this, ask your installer.

## What triggers an alarm

| Event | Priority at first | Needed |
|--------|---|-------|
| **Help call**: someone says "help", and confirms it or does not answer | emergency | Voice Application of 2026-12-19 or later |
| **KNX sensor**, for example water | emergency | all-KNX gateway with the Aragon KNX service |
| **Absence**: no movement for a long time although activity was expected | high | activity monitoring set up on the Maestro |
| **Routine** with an alarm | as the routine says, otherwise high | AI Boost to create the routine |
| **Unusual sound** | off | Sound Event Detection |

The priority decides how loud it gets:

| Priority | On the phone |
|---|---------|
| `normal` | one message; silent during the quiet hours set in Pushover |
| `high` | one message with sound, also during the quiet hours |
| `emergency` | repeats until somebody confirms it |
| `off` | no alarm |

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

### Step 1: Create the settings file

Log in to the Maestro as root and run:

```
cd /opt/aragon-maestro/aragon-alarm
ls /etc/aragon-alarm/config.json
```

If the file does not exist yet, create it from the example. (If it exists, skip
this command: it would replace your settings.)

```
install -m 600 config.example.json /etc/aragon-alarm/config.json
```

### Step 2: Enter your settings

Open the file:

```
nano /etc/aragon-alarm/config.json
```

Fill it in like this. Replace the texts in capital letters with your own codes:

```json
{
  "enabled": true,
  "app_token": "YOUR-PUSHOVER-API-TOKEN",
  "home_name": "Home Mueller",
  "language": "en",
  "gmail": {
    "address": "mueller.home@gmail.com",
    "app_password": "YOUR-APP-PASSWORD"
  },
  "email_only": [],
  "contacts": [
    {
      "name": "Anna",
      "user_key": "USER-KEY-OF-ANNA",
      "email": "anna@example.com"
    },
    {
      "name": "Ben",
      "user_key": "USER-KEY-OF-BEN",
      "email": ""
    }
  ],
  "types": {
    "help_call": "emergency",
    "absence": "high",
    "sound": "off",
    "custom": "high"
  },
  "knx": []
}
```

- **Without email:** leave `address`, `app_password` and the `email` of the contacts
  empty (`""`).
- Every text stands in quotation marks. There is a comma between two entries, but
  none after the last one.

Save with **Ctrl+O** and **Enter**, close with **Ctrl+X**. The settings apply within
seconds, without a restart.

Then check them, every time you change something. This sends nothing:

```
venv/bin/python alarm_cmd.py check
```

Every line should start with `OK`:

```
OK    Anna: devices annas-phone
OK    Ben: devices pixel
OK    Gmail login, 1 contact(s), 0 other recipient(s)
```

### Step 3: Test

Tell your contacts first: **a test goes to all of them.**

1. Put one phone on silent, as it would be at night.
2. Send a test emergency:

   ```
   venv/bin/python alarm_cmd.py test emergency
   ```

3. The phones show "Test alarm". Wait a minute: it sounds again.
4. Confirm it on one phone. The others get "Confirmed by ...".
5. Look at the result:

   ```
   venv/bin/python alarm_cmd.py list
   ```

   The last line shows `acknowledged by` and the name.

`alarm_cmd.py test` without "emergency" sends one normal message, for example after
you added a contact.

Repeat the test from time to time, and after somebody gets a new phone.

## All settings

| Setting | Meaning |
|---|------------|
| `enabled` | `true`: on. `false`: the service sends nothing |
| `app_token` | the API token from Pushover |
| `home_name` | shown at the start of every title, useful with more than one home. Can stay empty |
| `language` | language of the messages: `en`, `de` or `fr` |
| `gmail` | Gmail address and app password for sending. Leave both empty without email |
| `email_only` | addresses that routines may write to, but that get no alarms, for example `["service@example.com"]` |
| `contacts` | up to 10 people. `name` is shown when they confirm; `user_key` for alarms on the phone; `email` for copies. A contact needs at least one of the two |
| `types` | priority of each kind of alarm: `off`, `normal`, `high` or `emergency`. `custom` is an alarm of a routine that does not name a priority |
| `knx` | sensors that raise an alarm, see below |

At least one contact needs a `user_key`. Email alone raises no alarm on a phone, and
nobody could confirm it.

Use each person's own user key, not a Pushover group key: then you see who
confirmed.

## Water and other KNX sensors

Add one entry for each sensor under `knx`:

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

- `address`: the group address on which the sensor reports. Your installer finds it
  in ETS.
- `name`: shown in the alarm, for example "Water sensor kitchen reports an alarm."
- `alarm_value`: `true` if the sensor sends 1 in an alarm, `false` if it sends 0.
- `priority`: as in the table above.

A sensor raises one alarm until it is back to normal. Going back to normal does not
stop an alarm that nobody has confirmed: somebody should have a look.

Test each sensor for real, for example with a damp cloth on the water sensor.

## Alarms and emails from routines

In the Aragon chat you can create routines that send an alarm or an email:

- "When the freezer in the cellar goes above -10 degrees for 30 minutes, send an
  alarm 'The freezer is getting warm'."
- "Every day at 6:00, send an email to anna@example.com with a report of any issues
  on the Aragon system."

An alarm goes to all contacts. An email goes only to addresses in the settings: the
`email` of a contact, or one under `email_only`. More examples:
[Aragon Routines](routines-user-guide.md#alarms-to-phones).

- For a water sensor, use either the `knx` setting or a routine, not both. Otherwise
  every alarm comes twice. The `knx` setting is the safer choice: it also notices a
  leak that began while the Maestro was restarting.
- The same routine raises no second alarm within 10 minutes.
- Routines can send up to 10 emails an hour.

To try the report without a routine:

```
venv/bin/python alarm_cmd.py report anna@example.com
```

It arrives within one to three minutes. Add `detailed` at the end for the report
with every check.

## If something does not work

Run the check first:

```
cd /opt/aragon-maestro/aragon-alarm
venv/bin/python alarm_cmd.py check
```

| What you see | What to do |
|------|---------|
| `config.json is not valid JSON (line 12)` | look at that line and the one before: often a comma or a quotation mark is missing |
| `app_token must be 30 letters and digits` | the API token is incomplete, or the sample text is still there |
| `switched off, or app_token or contacts are missing` | set `enabled` to `true`; enter the token and at least one `user_key` |
| `FAIL` next to a contact's name | the user key is wrong, the API token is wrong (then for everybody), or the person has no active device in Pushover |
| `Gmail refused the address or app password` | create a new app password. It stops working when the Google password was changed |
| `email contacts, but gmail address or app_password is missing` | fill in `gmail`, or remove the `email` of the contacts |
| Everything `OK`, but the phone is silent | see [Setting Up Pushover, Step 3](pushover-setup-guide.md#step-3-make-sure-you-hear-an-emergency-at-night) |
| Everything `OK`, but no message at all | check in Pushover that the phone is active and the trial has not ended |
| Every alarm comes twice | the Maestro also sends Pushover messages from a Node-RED tab of your own: turn that tab off |
| The email does not arrive | look in the spam folder |

**Always run the check after a change.** If the settings file has a mistake, the
service keeps using the last correct settings only until the next restart, and the
Maestro restarts every night. After that, no alarms and no emails are sent until the
mistake is corrected. The system report in the Aragon chat shows such a mistake
("Is everything OK with the Maestro?"). If your daily report by email stops coming,
ask there.

More details for support:

```
systemctl status aragon-alarm
journalctl -u aragon-alarm -n 50
```

## Good to know

- **No internet at home:** the Maestro keeps trying for a day. The message shows when
  the event happened, not only when it arrived.
- **Restart of the Maestro:** an open alarm continues afterwards.
- **A sensor that is broken or has no connection raises no alarm.**
- **Your data:** the name of the home, the room and the event go through Pushover, and
  with email through Google. Tell your contacts that you entered their data.
- **Your codes** are stored in the settings file, which only root can read. Do not
  copy the file into emails or chats.
- **Turning it off:** set `enabled` to `false`.
