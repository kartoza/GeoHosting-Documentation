---
title: Managing QGIS Cloud Desktop
draft: true
context_id: nDU6LLGiXPTLADXY
---

# Managing QGIS Cloud Desktop from the Dashboard

This page is for the **Organisation Owner**. It explains how to manage End Users, their desktops, their databases and the costs from the GeoSpatialHosting (GSH) dashboard.

To create your organisation and your first End User, follow [Creating Your Instance](create_instance.md) first. You do not place an order for QGIS Cloud Desktop: you create an organisation, set up your payment method, add End Users and grant them access.

Choose your organisation in the sidebar to see its pages: **QGIS Cloud Desktop**, **End Users**, **PostgreSQL**, **Session log**, **Storage Log** and **Audit**. To add another organisation, use the menu next to the organisation name and click **New organisation…**.

!!! note
    The **QGIS Cloud Desktop** page asks you to set up your Paystack payment method before you can use it. An organisation is charged to the payment method of its owner. If you are not that owner, the page tells you who to ask.

## Manage End Users

Open **End Users**. The list shows each person's status:

| Status | Meaning |
| --- | --- |
| **Invited** | Added, but has not registered a passkey yet. |
| **Active** | Can sign in. |
| **Disabled** | Cannot sign in or start a desktop. |

![The End Users list with an invited, an active and a disabled user](../img/manage-end-users.png)

Use **Search by email** to find someone. Click a name to open their page.

### Add an End User

1. Click **Add End User**.
2. Enter the **Email** and **Display name**.
3. Click **Create End User**. The new user's page opens.

![The Add End User window with an email and a display name filled in](../img/manage-add-end-user.png)

### Invite them to sign in

Each row, and the top of the user's page, has these buttons:

- **Email enrolment link**: emails a link the person uses to register a passkey.
- **Copy enrolment link**: copies the same kind of link, so you can send it yourself.
- **Email sign-in link**: emails a link to the sign-in page with their email and organisation filled in. It does not register a passkey.
- **Disable end user** or **Re-enable end user**.

An enrolment link works once and expires after 7 days. See [Signing In](sign_in.md) for what the End User does with it.

## Grant QGIS Cloud Desktop

A new End User has no desktop yet.

1. Open the user's page.
2. Under **QGIS Cloud Desktop access**, choose the **Machine tier**. The list shows the processors, memory and hourly price of each tier.
3. Enter the **Initial storage (GiB)** for their home folder.
4. Turn **Enable filebrowser access** on or off.
5. Click **Grant QGIS Cloud Desktop**.

![The grant form with machine tier, initial storage and filebrowser access](../img/manage-grant-access.png)

Start with a smaller tier and switch up if the desktop is too slow. Storage can grow later but cannot shrink.

## Change a user's desktop

After you grant access, the same section of the user's page lets you change it.

![An End User page with tier, filebrowser, storage, database, budget and passkey sections](../img/manage-end-user-detail.png)

- **Switch tier**: choose a tier and click **Apply**. It takes effect the next time the user starts a desktop.
- **Filebrowser access**: turn the switch on or off and click **Apply**. It takes effect after the user ends and starts their session. The filebrowser lets the user upload and download files in the browser.
- **Persistent storage**: enter a **New size (GiB)** and click **Grow**.

!!! note
    The End User Portal does not show a link to the filebrowser. If a user cannot find it, contact [GSH support](../../../users/support_center.md).

Under **Destructive ops** you can:

- **Reassign to another End User**: moves the home folder to another person in the organisation. That person must not already have one.
- **Destroy persistent home**: deletes the user's files permanently and removes their desktop access.

Both are refused while the user has a session running. End the session first.

### Set a monthly budget

Under **Monthly budget**, enter an amount and click **Save**. The dashboard warns at 80% and 100% of the budget. It does not stop the user from working.

### Remove a passkey

The **Passkeys** section lists the devices the user has registered. Revoke the passkey of a lost device, then send a new enrolment link if they have no other passkey.

## Disable or delete an End User

**Disable end user** stops the person from signing in and ends a running session, usually within about a minute. Their files are kept, and storage is still charged. **Re-enable end user** restores access. If they had never registered a passkey, send them a new enrolment link.

To delete someone:

1. Make sure they have no session running.
2. Open their page and click **Delete End User**.
3. Choose what happens to their home folder:
    - **Destroy after N days (recommended)**: keeps the files for the number of **Days** you enter, then deletes them. Storage is charged until then.
    - **Reassign to another End User**: moves the files to someone else.
    - **Destroy now**: deletes the files immediately. They cannot be recovered.
4. Add a **Reason (optional)** and click **Delete End User**.

![The delete window with three choices for the home folder](../img/manage-delete-end-user.png)

## Connect databases

You register a PostgreSQL/PostGIS database once, then grant it to each End User who needs it.

### Register a database

1. Open **PostgreSQL** and click **Register PostgreSQL**.
2. If your organisation has a PostGIS instance on GSH, you can pick it under **Use an existing PostGIS instance**. You then only enter a **Name** and optional **Notes**.
3. Otherwise, enter **Name**, **Database**, **Host**, **Port**, **Admin user**, **Admin password** and **TLS mode**. The server must be reachable from the internet, not only from your own computer.
4. Click **Register**.

![The Register PostgreSQL form](../img/manage-register-postgresql.png)

The **Name** is the service name the user sees in QGIS. To remove a database from the list, click **Archive** on its row.

![The list of registered databases](../img/manage-postgresql.png)

### Grant database access

1. Open the End User's page.
2. Under **Database connections**, click **Grant**.
3. Choose the **PostgreSQL instance**.
4. Choose how the user signs in to the database:
    - leave **Username** and **Password** empty, and GSH creates and manages a database login for this user;
    - or enter the **Username** and **Password** of a login that already exists. GSH uses it as it is and does not change it.
5. For a Giswater database, you can enter a user under **Act as existing database user (optional)**.
6. Click **Grant**, or **Save** if you entered your own login.

If GSH shows a new password, copy it then: it is shown only once. The connection appears in the user's desktop the next time they start it. To remove access, click **Revoke** on the row.

## Watch sessions

Open **Session log**. It shows each session's user, tier, start, end, hours and cost. It lists active sessions first; use **Filter by status** to see ended or failed ones.

![The session log filtered to ended sessions](../img/manage-session-log.png)

To stop a running session, click the end button on its row and confirm. The user's unsaved work in QGIS can be lost, so warn them first.

## Limit session length

On the **QGIS Cloud Desktop** page, under **Session timeout**, choose one:

- **Use the platform default (12 hours)**;
- **Custom cap (hours)**: enter the number of hours;
- **No cap — sessions run until the user ends them**.

Click **Save policy**. GSH also closes sessions it detects as idle, by default after 30 minutes.

## See costs and export a statement

The **Compute + storage billing** section of the **QGIS Cloud Desktop** page shows one month.

1. Choose the **Period**.
2. Read the totals **By End User**, **Storage** and **By Tier**.
3. Click **CSV** or **PDF** to download the statement.

![The session timeout and billing sections of the QGIS Cloud Desktop page](../img/manage-desktop-page.png)

- Desktop time is added up per user and tier over the period, then rounded up to the next whole hour.
- Storage is charged by the day for the size allocated, whether or not the desktop is running.
- GSH bills your usage to your Paystack card in rand (ZAR), on the 1st of the month.

## Check the records

- **Storage Log** lists every time a home folder was created, grown, moved or destroyed.
- **Audit** checks that the storage and session records have not been altered. Click **Verify chain** next to a home folder or an End User.

![The storage log with two home folders created](../img/manage-storage-log.png)

![The Audit page with Verify chain buttons](../img/manage-audit.png)

## Archive the organisation

Archiving ends every session, removes every access grant and database grant, and marks every End User as deleted.

!!! warning
    Treat archiving as permanent. The confirmation window says it cannot be undone.

1. On the **QGIS Cloud Desktop** page, under **Archive**, click **Archive organisation**.
2. Choose **Schedule home destruction in N days (recommended)** or **Destroy homes now**.
3. Type the organisation name to confirm.
4. Click the **Archive** button.
