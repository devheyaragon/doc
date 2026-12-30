# Setting Up Pushover for Aragon Alarms

Pushover is an app that receives the alarms of your Maestro on your phone. This
guide shows how to create the accounts and where to find the two codes that the
Maestro needs:

| Code | What it is | How many |
|---|---|---|
| **API token** | identifies your Maestro as the sender | one for the home |
| **User key** | identifies the person who gets the alarms | one for each person |

Afterwards, continue with the [Alarm Service guide](alarm-service-user-guide.md).

## What it costs

Pushover is a service of Pushover, LLC, not of Aragon. You have your own account
and pay Pushover directly. As of December 2026:

- 30 days free trial.
- Then 4.99 US dollars, once, for each platform (iPhone/iPad, Android or
  desktop) that a person uses. There is no subscription.
- 10,000 messages a month are included.

Current prices: <https://pushover.net/pricing>.

**After the trial, a phone without the purchase gets no more alarms.** Buy the
license in good time, for every person who should be alerted.

## Step 1: Every person: install the app and create an account

Each person who should get alarms does this on their own phone.

1. Install **Pushover** from the App Store (iPhone) or Google Play (Android).
2. Open the app. It guides you through creating an account and registering the
   phone. Allow notifications when the phone asks.
3. Find your **user key**: 30 letters and digits. Pushover sends it by email. It
   is also in the app's **Settings** and, after you log in, at the top of
   <https://pushover.net>.
4. Give the user key to the person who sets up the Maestro. It goes on the Maestro's web
   page: **Alarms**, **Contacts**, **Add a contact**.

One account can have several devices, for example a phone and a tablet. The
alarms arrive on all of them.

## Step 2: One person: create the API token for the Maestro

Only one person does this, for the whole home.

1. Log in at <https://pushover.net>.
2. Open <https://pushover.net/apps/build> (or **Create an Application/API Token**
   at the bottom of the start page).
3. **Name:** for example *Aragon*. Your phone shows this name as the sender. The
   other fields and the icon are optional.
4. Accept the terms and click **Create Application**.
5. Copy the **API Token**: 30 letters and digits.
6. Enter it on the Maestro's web page: **Alarms**, **Accounts**, **Pushover API token**,
   then **Save**.

Do not mix up the two codes: the user key is on the start page, the API token is
on the page of the application you just created.

## Step 3: Make sure you hear an emergency at night

A phone in silent mode or in "Do Not Disturb" stays quiet unless you allow
Pushover to make a sound. Do this on every phone.

**iPhone**

1. In the Pushover app, open **Settings** and turn on **Critical Alerts** for
   emergency priority, and for high priority if you want that too.
2. Confirm the question that the iPhone shows.
3. Choose the volume for these alerts in the Pushover app. They do not follow the
   volume of the phone.

**Android**

1. Swipe down from the top of the screen, then tap and hold **Do Not Disturb**.
2. Tap **Apps**, then **Add apps**, and choose **Pushover**.
3. Tap **Allow all notifications** and check that all options are on.
4. In the phone's battery settings, exclude Pushover from battery optimization.
   Otherwise alarms can arrive late.
5. In the settings of the Pushover app, you can choose to play its sounds as
   alarms. They are then heard when the phone is on silent.

The menus differ between phone makers and versions. Pushover's own help:
[Do Not Disturb on Android](https://support.pushover.net/i258-overriding-do-not-disturb-on-android),
[no notifications](https://support.pushover.net/i15-not-receiving-notifications-for-pushover-messages).

**Always test it:** put the phone on silent and click **Test an emergency** on the
page **Alarms**, as shown in Step 3 of the [Alarm Service guide](alarm-service-user-guide.md#step-3-test).

## Keep the codes private

Anyone who has both codes can send messages to your phone. Do not post them or
send them to anyone who does not need them. If the API token became known, create a
new one in Pushover and enter it in the Maestro.
