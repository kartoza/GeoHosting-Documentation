---
title: Passkeys
---

# Passkeys

A passkey lets you sign in to GeoSpatialHosting (GSH) without typing a password. Your device keeps the passkey, and you confirm each sign-in the same way you unlock the device: with your fingerprint, your face, your screen lock PIN or a security key. A password manager such as Bitwarden can also keep passkeys.

Passkeys are safer than passwords. Nobody can guess one, and a fake website cannot trick you into handing one over.

This page explains how to:

- [add a passkey](#add-a-passkey);
- [turn on passkey sign-in](#turn-on-passkey-sign-in);
- [sign in with a passkey](#sign-in-with-a-passkey);
- [rename or revoke a passkey](#rename-or-revoke-a-passkey);
- [recover a lost passkey](#recover-a-lost-passkey).

!!! note
    You need a browser that supports passkeys. Recent versions of Chrome, Edge, Firefox and Safari all do. If your browser does not, the passkey buttons do not show.

## Add a passkey

1. [Sign in](index.md) with your email and password.
2. Open the <span class="ui-page-label">Dashboard</span>, then <span class="ui-page-label">Profile</span>. The last two rows of the page are your sign-in methods: **Password** and **Passkey**.

    <div class="image-with-caption">
      <img src="../img/passkey-login-methods-off.png" alt="The Password and Passkey rows on the Profile page">
    </div>

3. Click the **Passkey (0 registered)** row. The <span class="ui-generic-label">Passkeys</span> popup opens.
4. Type a name in **New passkey name** that tells you which device this is, such as "Work laptop" or "Phone". If you leave it empty, the passkey is called "Passkey".
5. Click <span class="ui-generic-label">Add passkey</span>.

    <div class="image-with-caption">
      <img src="../img/passkey-add.png" alt="Naming a new passkey">
    </div>

6. Your browser asks you to confirm, for example with your fingerprint or your screen lock. Follow its steps.

The message "Passkey added." shows, and the passkey appears in the list with the date you created it.

<div class="image-with-caption">
  <img src="../img/passkey-list.png" alt="The new passkey in the list">
</div>

You can add more than one passkey, for example one on your laptop and one on your phone.

## Turn on passkey sign-in

Adding a passkey does not turn on passkey sign-in. Close the popup and turn on the switch at the end of the **Passkey** row.

<div class="image-with-caption">
  <img src="../img/passkey-login-methods-on.png" alt="Password and passkey sign-in both turned on">
</div>

You can now sign in with either your password or your passkey.

If you only want to use passkeys, turn off the switch on the **Password** row. GSH keeps at least one way to sign in turned on, so:

- you can turn off password sign-in only after you have added a passkey and turned on passkey sign-in;
- you cannot turn off passkey sign-in while password sign-in is off;
- you cannot revoke your last passkey while password sign-in is off.

## Sign in with a passkey

1. Click <span class="ui-generic-label">Sign in</span> in the top navigation bar.
2. Click <span class="ui-generic-label">Sign in with passkey</span>. You can type your email first, but you do not have to.

    <div class="image-with-caption">
      <img src="../img/passkey-sign-in.png" alt="The Sign in with passkey button">
    </div>

3. Choose your passkey and confirm on your device.

You are signed in, and the date you last used the passkey is updated on the Profile page.

## Rename or revoke a passkey

Open <span class="ui-page-label">Profile</span> and click the **Passkey** row to see your passkeys. Each one shows its name, when you created it and when you last used it.

- **Rename**: click <span class="ui-generic-label">Rename</span>, type the new name, and press Enter or click the tick. Press Escape to cancel.
- **Revoke**: click <span class="ui-generic-label">Revoke</span>, then <span class="ui-generic-label">Confirm revoke</span>. The passkey can no longer sign in to your account. Revoke a passkey when you lose the device or stop using it.

## Recover a lost passkey

If you lost the device that keeps your passkey and cannot sign in with your password, you can set up a new passkey from a link sent to your email.

1. Click <span class="ui-generic-label">Sign in</span> in the top navigation bar.
2. Click **Lost your passkey?**.
3. Enter the email of your account and click <span class="ui-generic-label">Send recovery link</span>.

    <div class="image-with-caption">
      <img src="../img/passkey-recovery-request.png" alt="Asking for a passkey recovery link">
    </div>

    The message says a link was sent if an account uses that email. GSH does not tell whether an account exists, so nobody can use this form to find out who has an account.

4. Open the email and click its link. The link works once, and stops working after the time given in the email.
5. On the <span class="ui-page-label">Set up a new passkey</span> page, click <span class="ui-generic-label">Create passkey</span> and confirm on your device.

    <div class="image-with-caption">
      <img src="../img/passkey-recovery-page.png" alt="Setting up a new passkey from the recovery link">
    </div>

The message "Passkey saved. You are signed in." shows. The new passkey is added to your account, and passkey sign-in is turned on.

Your old passkeys are not removed. Open <span class="ui-page-label">Profile</span> and revoke the passkey of the device you lost.

If the page says "This link has expired or was already used.", go back to step 1 and ask for a new link.
