---
layout: panoply-doc
title: Panoply privacy policy
description: Panoply collects nothing, sends nothing and has no servers. What the app can access on your iPhone, and why.
permalink: /panoply/privacy-policy/
redirect_from: /pano-slicer/privacy-policy/
---

# Panoply Privacy Policy

**Effective date:** 2026-06-01
**Last updated:** 2026-12-29

This privacy policy explains how Panoply ("Panoply", "the app", "we", "I" — Panoply is published by Marcos Barbero, a solo independent developer) handles your information. Panoply is an iOS application distributed via the Apple App Store.

The short version: Panoply collects nothing, transmits nothing, and has no servers. The long version follows.

## 1. Information collected

**Panoply does not collect, store, transmit, or share any personally identifiable information.**

Specifically, Panoply does not collect:

- Your name, email address, phone number, postal address, or Apple ID.
- Your location, GPS coordinates, or IP address.
- Your contacts, calendar entries, or messages.
- Your device identifier (IDFA / IDFV), advertising ID, or any cross-app identifier.
- Analytics on which buttons you tap, which features you use, or how long you spend in the app.
- Crash reports (Panoply does not embed any third-party crash reporting SDK; Apple's first-party crash reporting can be enabled or disabled by you in your device's Settings → Privacy & Security → Analytics & Improvements).

## 2. Access to your data

Panoply asks for iOS photo-library access:

- **Picking photos.** When you tap "Choose a photo" or a mode tile, iOS presents the system Photos picker. The picker — not Panoply — decides which photos to show. Panoply receives only the photo(s) you explicitly select. If you use iOS's Limited Photo Library Access, Panoply sees only the subset you have authorised.
- **Saving exports (read-write).** When you tap **Export carousel**, **Save to Panoply album**, or **Export video**, Panoply writes the result into a dedicated **"Panoply"** album in your Photos. Saving into a named album requires read-write access, because Panoply has to read your library to locate that album and reuse it across exports (rather than creating a duplicate every time). Panoply uses this access **only** to find and write to its own album — it does not open, scan, index, or transmit any other photos in your library. If you grant Limited access instead, your exports still save successfully; they may simply not be grouped into the album.

This access is revocable at any time via iOS Settings → Panoply.

## 3. On-device storage

Panoply stores the following data on your device only:

- Your chosen export format (JPEG or PNG) in `UserDefaults` so the Settings sheet picker remembers your preference between launches. This is in the app's private container and is removed when the app is uninstalled.
- The identifier of your "Panoply" album in `UserDefaults`, so each export is added to the same album instead of creating duplicates. This is an opaque on-device reference, also in the app's private container.
- Temporary tile files during export, in the app sandbox's `tmp/` directory. These are deleted by iOS automatically; they never leave the sandbox.

Panoply does **not** maintain a database, history log, or exportable settings file. Nothing Panoply writes ever leaves your device.

## 4. Subscriptions

Panoply offers an optional **Premium** subscription (monthly or annual) through the Apple App Store. Subscriptions are handled entirely by Apple's StoreKit infrastructure:

- The payment transaction is between you and Apple. Panoply never sees your payment method, billing address, or Apple ID email.
- Your subscription status is resolved on-device by Apple's StoreKit; Panoply asks StoreKit "is the current user Premium?" and StoreKit answers locally. Panoply never queries a separate backend to verify your subscription.
- **Restore Purchases** in the Settings sheet calls Apple's StoreKit `AppTransaction.refresh()`; the request goes Apple ↔ Apple.

Subscription management (cancellation, refunds) is performed via your Apple ID, not via Panoply. The Settings sheet's "How to cancel subscription" link opens Apple's subscription-management page (`https://apps.apple.com/account/subscriptions`).

## 5. Third-party SDKs

**Panoply embeds zero third-party SDKs**. The app uses only:

- Apple frameworks: `SwiftUI`, `PhotosUI`, `Photos`, `ImageIO`, `CoreGraphics`, `StoreKit`, `Foundation`, `Observation`.
- The Panoply source code itself.

There is no analytics SDK, no crash-reporting SDK, no advertising SDK, no attribution SDK, no chat / support SDK, no A/B testing SDK.

## 6. Networking

Panoply does not make any network requests during normal operation. The slicing pipeline runs entirely on-device. The only network activity associated with the app is:

- App Store / StoreKit requests, initiated by Apple's StoreKit framework when you interact with the paywall or tap Restore Purchases. Panoply does not initiate, route, or modify these requests.
- iOS's automatic background activity (notifications about app updates, Apple's anti-fraud receipt validation, etc.), which is invisible to Panoply and managed entirely by the OS.

## 7. Children

Panoply does not knowingly collect any information from anyone, including children. The app does not present any age gate because there is no collection or processing to gate.

## 8. Changes to this policy

If Panoply ever ships a feature that changes any claim in this document — for example, adding optional crash reporting that you must explicitly opt into — this policy will be updated in advance of the feature shipping, and the **Last updated** date at the top of this page will change.

Major changes will be communicated in the app's release notes on the App Store.

## 9. Contact

Questions about this policy can be sent to **panoply@marcosbarbero.com**.

The canonical public URL of this policy is <https://marcosbarbero.github.io/docs/panoply/privacy-policy/>.
