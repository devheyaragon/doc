# Setting Up Gmail for Aragon Emails

The alarm service of your Maestro can send emails: a copy of every alarm, and
emails from routines, for example a daily report on the Maestro. It sends them
from a Gmail account of yours. This guide shows how to prepare the account.

Email is optional. Alarms on the phone work without it. The Maestro sends through
Gmail only, but the emails can go to any address. Why it needs an account at all:
see [Why can't the Maestro simply send emails by itself?](#why-cant-the-maestro-simply-send-emails-by-itself)

You need two things at the end:

- the **Gmail address**
- an **app password**: 16 characters that Google makes for the Maestro. It is not
  your Google password.

Afterwards, continue with the [Alarm Service guide](alarm-service-user-guide.md).

## Step 1: Choose the account

**We recommend a separate Gmail account for the Maestro.** An app password gives access to the whole mailbox, and
it is stored on the Maestro. With a separate account, your private emails are not
affected.

Example of an address: *mueller.home@gmail.com*

To create one:

1. Log out of your other Google accounts, or use a private browser window.
2. Open <https://accounts.google.com/signup>.
3. Click **Create account**, choose **For my personal use** and follow the steps.
   Google may ask for a phone number.

You can also use a Gmail account that you already have. These accounts **cannot**
create app passwords:

- accounts of a company, school or other organization
- accounts with Google's Advanced Protection
- accounts whose 2-Step Verification uses security keys only

## Step 2: Turn on 2-Step Verification

Google gives app passwords only to accounts with 2-Step Verification.

1. Log in at <https://myaccount.google.com>.
2. Open **Security & sign-in**.
3. Under "How you sign in to Google", choose **Turn on 2-Step Verification** and
   follow the steps.

## Step 3: Create the app password

1. Open <https://myaccount.google.com/apppasswords> with the same account.
2. Enter a name, for example *Aragon*, and click **Create**.
3. Google shows 16 characters in four groups. Copy them: Google shows them only
   this once.
4. Enter the Gmail address and the app password on the Maestro's web page: **Alarms**,
   **Accounts**, **Gmail for emails**, then **Save**. With or without the spaces, both work.

If the page says that app passwords are not available, check Step 2 and the list in
Step 1.

## Why can't the Maestro simply send emails by itself?

It could try, but you could not rely on the emails arriving.

- **Mail services distrust home connections.** Infected home computers are
  often used to send spam. Many internet providers therefore block direct sending, and
  many mail services refuse emails that come straight from a home connection.
- **The sender must be verifiable.** Gmail, for example, expects a sender with its own
  internet domain, set up so that its emails can be checked. Otherwise they go to
  spam or are refused. A Maestro at home has no such domain.
- **An alarm must not get lost silently.** With your own account, Gmail accepts the
  email from a known sender, and the Maestro sees at once if the login fails.

**Why not through a mail server of Aragon?** Then the emails about your home would
pass through our server. Every Maestro would also need access to that server, and if
one access were misused for spam, the emails of all homes could be blocked. With
your own account, you stay in control and can take the access away at any time.

**The simplest way is to leave email out.** Alarms on the phone need only Pushover.
You need Gmail only for email copies and for emails from routines.

## Good to know

- **If you change your Google password, all app passwords stop working.** Create a
  new one and enter it in the Maestro. Until then no emails are sent. Alarms on the
  phone still work.
- To take the access away, open the page of Step 3 and remove *Aragon*.
- Google recommends "Sign in with Google" instead of app passwords where an app
  offers it. The alarm service does not offer it.
- The emails appear in the **Sent** folder of the account.
- The first emails may land in the recipient's spam folder. Mark them as "not
  spam".

Google's own help: [2-Step Verification](https://support.google.com/accounts/answer/185839),
[app passwords](https://support.google.com/accounts/answer/185833),
[rules for senders](https://support.google.com/mail/answer/81126).
