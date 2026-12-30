---
title: Signing In to QGIS Cloud Desktop
draft: true
context_id: nDU6LLGiXPTLADXY
---

# Signing In to QGIS Cloud Desktop

This page is for **End Users**. You do not have a GeoSpatialHosting (GSH) password. You sign in to the QGIS Cloud Desktop Portal with a passkey: your fingerprint, face, screen lock, phone or security key.

There are two steps to know about:

1. the [enrolment link](#register-with-your-enrolment-link), which you use once to register a passkey;
2. opening your desktop, which asks for a [desktop password](#open-your-desktop-with-a-password) or uses [single sign-on](#open-your-desktop-with-single-sign-on).

!!! note
    You may see this called "signing in with a token". There is no box where you type a token. The token is inside your enrolment link: opening the link is enough.

## Register with your enrolment link

Your Organisation Owner emails you the link or sends it another way. It works once and expires after 7 days.

1. Open the link. Opening it signs out any GSH account already signed in to this browser.
2. Check that the page shows your email and organisation.
3. Enter a **Device name**, then click **Register passkey**.
4. Follow your browser's steps.
5. Click **Continue to sign in**.

![The Register your passkey page with the device name filled in](../img/sign-in-enrolment.png)

## Sign in to the portal

1. Open [the sign-in page](https://geospatialhosting.com/#/sign-in).
2. Enter your **Email**.
3. Enter your **Organisation**: the short name your Organisation Owner gave you. A sign-in link from your owner fills in both fields.
4. Click **Sign in with passkey** and confirm on your device.

![The sign-in page with the email and organisation filled in](../img/sign-in-form.png)

You stay signed in for 24 hours. To learn how to start a desktop, see [First Log In](first_login.md).

## Open your desktop

When your desktop is running, the portal shows **Your QGIS Desktop is running**. What happens next depends on how GSH is set up. Look under the **Open QGIS Desktop ↗** button.

### Open your desktop with a password

If you see **User:** and **Get password**, your desktop asks for its own password.

1. Click **Get password**. The password is copied to your clipboard.
2. Click **Open QGIS Desktop ↗**.
3. Enter your email as the user name, then paste the password.

![The portal showing the desktop user name and the Get password link](../img/sign-in-desktop-password.png)

### Open your desktop with single sign-on

If you see only **Open QGIS Desktop ↗**, your desktop uses single sign-on (OpenID Connect, OIDC). You do not need another password.

1. Click **Open QGIS Desktop ↗**.
2. If the GSH sign-in page appears, sign in with your passkey. You then go to your desktop.

![The portal with only the Open QGIS Desktop button](../img/sign-in-single-sign-on.png)

The same sign-in protects your filebrowser, if your owner turned it on.

Only you can open your desktop. If you see "This client belongs to another user.", this browser is signed in as a different End User. Sign out of the portal and sign in as yourself.

## Passkeys

In the portal, **My passkeys** lists your devices.

- Click **Add another passkey** to register a second device, so you can still sign in if you lose one. GSH only allows this for a few minutes after you sign in. If it fails, sign out, sign in and try again.
- Remove the passkey of a device you no longer use.

If you lose your only passkey, ask your Organisation Owner for a new enrolment link.

## Problems

| What you see | What to do |
| --- | --- |
| **Enrolment failed** | The link was already used or has expired. Ask for a new one. |
| Sign-in fails | Check the email and organisation. If you have not used your enrolment link yet, use it first. If your account is disabled, ask your Organisation Owner. |

If you belong to more than one organisation, each one has its own enrolment link, passkey and home folder.
