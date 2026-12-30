---
layout: panoply-doc
title: Panoply support
description: Get help with Panoply. Where your exports are saved, how Premium and the watermark work, how to cancel, and how to reach the developer by email.
permalink: /panoply/support/
redirect_from: /pano-slicer/support/
---

# Panoply Support

The fastest way to reach me is **[panoply@marcosbarbero.com](mailto:panoply@marcosbarbero.com)**. I'm a solo independent developer, so replies come from a human, not a queue.

## What to include

To help me triage faster:

- The app version + build, shown in **Settings → About → Version** (e.g. `1.0 (30)`).
- Your phone's model and its iOS or Android version.
- One screenshot of the unexpected behaviour, if it's a visual or layout problem.
- For export issues — the slicing mode (Carousel or Grid), the spec you chose (e.g. `3 tiles at 3:4`), and whether the source photo was a panorama, portrait, or square.

If you'd rather not send a screenshot, a one-sentence description of what you expected versus what happened is enough.

## Common questions

### Where are the sliced tiles?

On iPhone, Panoply saves every export to a **Panoply** album in the Photos app, and it also shows up in **Recents**. On Android, look in your gallery app. Tiles land one after another, in the order Panoply slices them.

If nothing appears in Photos on an iPhone after an export, check **Settings → Panoply → Photos**. The permission needs to be **Full Access** or **Limited Access**. With Limited Access your exports are still saved, but they may not be grouped into the Panoply album.

### How do I jump to Photos or Instagram after exporting?

The success overlay gives you **Photos** and **Instagram** shortcut pills below the "Saved to your camera roll" headline. Tap either to launch the destination app directly — Photos lands you on the camera roll so you can confirm the tiles; Instagram lands you on its library picker so you can start a new post right away. The Instagram shortcut only appears if Instagram is installed on the device.

### Why is there a "Panoply" watermark on my tiles?

The Free tier puts the Panoply name and toucan in the bottom-right corner of each tile, and larger and faded in the middle. Premium removes it on every export. See the **Subscription** section of the in-app **Settings** sheet to upgrade.

If you upgraded but the watermark is still showing, tap **Settings → Subscription → Restore purchases** — that asks the App Store or Google Play again. If the banner still says "Free" after a successful restore, send me an email with the date and country of purchase.

### Why does saving open the Premium page?

Carousels of 2 or 3 tiles are free. Longer carousels, up to 20 tiles, and every other tool need Premium. You can set everything up and see the preview first. After you buy Premium, tap save again and your work is saved.

### Why does my image look cropped in the workspace?

The slicing grid sits inside the image's visible fit-rect (see [the privacy policy → on-device storage]({{ site.baseurl }}/panoply/privacy-policy/) if you're curious why everything is local). To compose, pinch to zoom in and drag to pan — the grid is fixed, the image moves underneath. Double-tap to reset.

### Can I cancel my subscription?

Yes, any time, in the store you bought it from. On iPhone that is [your App Store subscriptions](https://apps.apple.com/account/subscriptions), on Android [your Google Play subscriptions](https://play.google.com/store/account/subscriptions). Cancellation takes effect at the end of the current billing period; Premium features stay available until then.

### Can I get a refund?

Refunds are handled by the store, not by Panoply. For the App Store, go to <https://reportaproblem.apple.com>. For Google Play, follow [Google's refund steps](https://support.google.com/googleplay/answer/2479637). Sign in with the account that made the purchase and pick Panoply from the list.

## What I can't help with

- Store account and billing issues. Apple and Google handle all subscription billing, including refunds. I can't see your payment history, your account's email, or your subscription status from the developer side — that's by design.
- Instagram or third-party app behaviour. Panoply writes tiles to your camera roll; from there, whichever app you upload them to (Instagram, Pinterest, Threads) decides how to render. If a destination crops the tile, that's the destination's call, not Panoply's.
- Custom feature requests on a deadline. Solo developer means a small bus factor — I prioritise bug fixes over feature requests when capacity is tight.

## Response time

Most emails get a reply within 48 hours on weekdays (Europe / Berlin time). Weekends I may be slower. If something is genuinely urgent — say, a crash that blocks every export on every photo — flag the urgency in the subject line and I'll bump it.

## Privacy

This page exists purely to reach me. Panoply itself collects nothing — see the [Privacy Policy]({{ site.baseurl }}/panoply/privacy-policy/) for the full posture. If you email me, your message is stored in my personal email account; I delete support correspondence after the issue is resolved unless the conversation is useful as a future support article (in which case I'd anonymise any identifying detail first).
